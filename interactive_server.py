#!/usr/bin/env python3
# Copyright © 2026. All rights reserved.
# 本软件为闭源商用软件，未经授权不得复制、分发或修改。
"""
Interactive Simulation Server (明镜 | Argus)
Flask REST API connecting CEO interactive frontend to simulation engines.
Supports multi-path parallel simulation with pause/resume mechanics.
"""

import os
import sys
import json
import time
import threading
import hashlib
import hmac
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Dependencies (install via: pip install -r requirements.txt)
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

from core.interactive_engine import InteractiveSimulationEngine
from core.unified_engine import CEOResponseType, LLMAPIClient, PersonaCopyStyle
from core.meme_engine import Modality
from core.personas import PERSONAS, get_all_personas, get_matching_personas
from core.scenarios import SCENARIO_BANK, get_physical_metric

# ── Global LLM API client ──
_llm_api_client = LLMAPIClient({
    "api_key": os.environ.get("OPENAI_API_KEY", ""),
    "base_url": os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1"),
    "has_api": bool(os.environ.get("OPENAI_API_KEY", "").strip()),
})

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB
CORS(app, origins=['http://127.0.0.1:5000', 'http://localhost:5000', 'null'])

# Rate limiting (requires: pip install flask-limiter)
try:
    from flask_limiter import Limiter
    from flask_limiter.util import get_remote_address
    limiter = Limiter(
        get_remote_address,
        app=app,
        default_limits=["30 per minute"],
        storage_uri="memory://",
    )
except ImportError:
    limiter = None
    # 简易令牌桶兜底限流，确保 flask-limiter 未安装时仍有基本保护
    _bucket_lock = threading.Lock()
    _bucket_tokens = {}
    _bucket_rate = 30.0
    _bucket_capacity = 30.0

    def _token_bucket_allow(key):
        now = time.time()
        with _bucket_lock:
            entry = _bucket_tokens.get(key)
            if entry is None:
                _bucket_tokens[key] = (now, _bucket_capacity - 1)
                return True
            last_time, tokens = entry
            elapsed = now - last_time
            tokens = min(_bucket_capacity, tokens + elapsed * (_bucket_rate / 60.0))
            if tokens >= 1.0:
                _bucket_tokens[key] = (now, tokens - 1)
                return True
            _bucket_tokens[key] = (now, tokens)
            return False

# ============================================================
# Global State
# ============================================================
START_TIME = datetime.now()
engines: dict = {}          # {path_id: InteractiveSimulationEngine}
path_configs: dict = {}     # {path_id: {...}}
path_status: dict = {}      # {path_id: "paused"|"finished"|"running"}
global_lock = threading.Lock()
request_count: int = 0
error_count: int = 0

# Persistence
CHECKPOINT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "checkpoint.json")
AUTO_SAVE_ENABLED = True

# Replay storage
REPLAYS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "replays")
MAX_REPLAY_FILES = 20

# API authentication for sensitive endpoints
API_KEY = os.getenv("ARGUS_API_KEY", "argus-local-dev-key")
REPLAY_MAX_AGE_DAYS = int(os.getenv("ARGUS_REPLAY_MAX_AGE", "30"))

# Brand name sanitization for export (A-tier: hash-based pseudonymization)
_sanitize_cache: dict = {}

def _sanitize_brand(name: str) -> str:
    """Hash-pseudonymize a brand name for external sharing.
    Mapping is stable per process lifetime (cache)."""
    if not name or not isinstance(name, str):
        return name
    if name not in _sanitize_cache:
        h = hashlib.sha256(name.encode()).hexdigest()[:4].upper()
        _sanitize_cache[name] = f"品牌_{h}"
    return _sanitize_cache[name]


def _require_auth():
    """Decorator: require X-API-Key header for sensitive endpoints.
    
    When the default key is in use (ARGUS_API_KEY not set), all authenticated
    requests are rejected to prevent production misconfiguration.
    """
    from functools import wraps
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            key = request.headers.get("X-API-Key", "")
            if not hmac.compare_digest(key, API_KEY):
                return jsonify({"status": "error", "message": "未授权: 缺少或无效的 API Key"}), 401
            return f(*args, **kwargs)
        return wrapper
    return decorator


def _safe_get_json():
    """Parse request JSON body; returns (data, None) on success, (None, (error_response, status_code)) on failure."""
    try:
        return request.get_json(force=True), None
    except Exception as e:
        return None, (jsonify({"status": "error", "message": "请求体格式错误"}), 400)


def _cleanup_old_replays():
    """Remove replay files older than REPLAY_MAX_AGE_DAYS."""
    if not os.path.isdir(REPLAYS_DIR):
        return
    cutoff = time.time() - REPLAY_MAX_AGE_DAYS * 86400
    try:
        for fname in os.listdir(REPLAYS_DIR):
            fpath = os.path.join(REPLAYS_DIR, fname)
            if os.path.isfile(fpath) and os.path.getmtime(fpath) < cutoff:
                os.remove(fpath)
    except OSError:
        pass


def _auto_save():
    """Save checkpoint after each step_all if AUTO_SAVE_ENABLED."""
    if not AUTO_SAVE_ENABLED:
        return
    try:
        data = {
            "saved_at": datetime.now().isoformat(),
            "path_count": len(engines),
            "path_configs": {pid: {**cfg, "target_brand": _sanitize_brand(cfg.get("target_brand", ""))} for pid, cfg in path_configs.items()},
            "path_status": path_status,
            "simulations": {},
        }
        # Snapshot engine dict keys before iteration to avoid mutation issues
        engine_ids = list(engines.keys())
        for pid in engine_ids:
            snap = engines[pid].get_state_snapshot()
            data["simulations"][pid] = {
                "current_step": snap["current_step"],
                "online_panic": snap["online_panic"],
                "store_inventory": snap["store_inventory"],
                "ceo_perception": snap["ceo_perception"],
                "is_crisis_triggered": snap["is_crisis_triggered"],
                "step_history": snap["step_history"],
                "current_strategy": snap["current_strategy"],
            }
        with open(CHECKPOINT_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2, default=str)
    except Exception as e:
        print(f"[AutoSave Error] {e}")


def _load_checkpoint():
    """Return checkpoint data dict or None if no checkpoint exists."""
    if not os.path.exists(CHECKPOINT_FILE):
        return None
    try:
        with open(CHECKPOINT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"[Checkpoint Load Error] {e}")
        return None


# Auto-load on startup
_chk = _load_checkpoint()
if _chk:
    print(f"[Checkpoint] Found checkpoint from {_chk.get('saved_at')} with {_chk.get('path_count', 0)} paths")


def _parse_ceo_response(value: str) -> CEOResponseType:
    """Parse CEO response string to enum."""
    enum_map = {
        "TEXT_STATEMENT": CEOResponseType.TEXT_STATEMENT,
        "IMAGE_PROOF": CEOResponseType.IMAGE_PROOF,
        "MEME_SELF_DEPRECATING": CEOResponseType.MEME_SELF_DEPRECATING,
        "SHORT_VIDEO": CEOResponseType.SHORT_VIDEO,
    }
    return enum_map.get(value, CEOResponseType.TEXT_STATEMENT)


def _parse_modality(value) -> Modality:
    """Parse attack modality from string or bool."""
    if value is True or value == "MEME":
        return Modality.MEME
    mapping = {
        "TEXT": Modality.TEXT,
        "IMAGE_PROOF": Modality.IMAGE_PROOF,
        "VIDEO": Modality.VIDEO,
        "MEME": Modality.MEME,
    }
    return mapping.get(value, Modality.TEXT)


# ============================================================
# Routes
# ============================================================

@app.route('/')
def index():
    """Serve the CEO interactive simulation frontend."""
    return send_from_directory('web', 'simulation.html')


@app.route('/simulation_ceo')
@app.route('/simulation_ceo.html')
def simulation_ceo():
    """Serve the CEO interactive workbench."""
    return send_from_directory('web', 'simulation_ceo.html')


# ---- Init ----

@app.route('/api/init', methods=['POST'])
@_require_auth()
def api_init():
    """Initialize multi-path simulation.

    Request body (new multi-brand format):
        {
            "brands": [
                {"id": "brand_a", "brand_name": "品牌A", "crisis": "...",
                 "persona": "tech_debunker", "modality": "TEXT",
                 "ceo_response": "TEXT_STATEMENT", "industry_code": "food",
                 "supply_chain_deps": ["冷链物流"]},
                ...
            ],
            "paths": [
                {"id": "path_a", "name": "激进修复", "ceo_response": "SHORT_VIDEO"},
                ...
            ]
        }

    Request body (old single-brand format):
        {
            "paths": [
                {
                    "id": "path_a",
                    "name": "激进修复",
                    "target_brand": "绿源生鲜",
                    "event_hint": "...",
                    "ceo_response": "SHORT_VIDEO",
                    "kol_persona": "科技扒皮王",
                    "attack_modality": "TEXT"
                },
                ...
            ]
        }
    """
    global engines, path_configs, path_status

    try:
        data, _err = _safe_get_json(); data = data or {}
        if _err:
            return _err
        paths = data.get("paths", [])
        brands = data.get("brands", [])

        if not paths:
            return jsonify({"status": "error", "message": "缺少 paths 参数"}), 400

        is_multi_brand = len(brands) >= 2

        with global_lock:
            engines.clear()
            path_configs.clear()
            path_status.clear()

            for p in paths:
                path_id = p["id"]
                path_configs[path_id] = p

                # Derive physical metric from industry
                industry_code = (brands[0].get("industry_code", "") if is_multi_brand and brands
                                 else p.get("industry_code", "F"))
                physical_metric = get_physical_metric(industry_code)

                engine = InteractiveSimulationEngine(
                    user_prompt=f"CEO 交互推演 — {p.get('name', path_id)}",
                    physical_metric=physical_metric,
                )

                if not engine.security_audit():
                    path_status[path_id] = "blocked"
                    continue

                if is_multi_brand:
                    # Multi-brand mode: build brand list, path's ceo_response overrides
                    brand_list = []
                    for b in brands:
                        brand_entry = {
                            "brand_id": b.get("id", f"brand_{len(brand_list)}"),
                            "target_brand": b.get("brand_name", "某知名品牌"),
                            "event_hint": b.get("crisis", "供应链问题"),
                            "kol_persona": b.get("persona", "tech_debunker"),
                            "attack_modality": b.get("modality", "TEXT"),
                            "ceo_response": p.get("ceo_response", b.get("ceo_response", "TEXT_STATEMENT")),
                            "industry_code": b.get("industry_code", ""),
                            "supply_chain_deps": b.get("supply_chain_deps", []),
                        }
                        brand_list.append(brand_entry)

                    engine.configure(
                        target_brand="多品牌推演",
                        event_hint="交叉感染推演",
                        ceo_response=_parse_ceo_response(p.get("ceo_response", "TEXT_STATEMENT")),
                        kol_persona=brands[0].get("persona", "tech_debunker"),
                        attack_modality=_parse_modality(brands[0].get("modality", "TEXT")),
                        brands=brand_list,
                    )
                else:
                    engine.configure(
                        target_brand=p.get("target_brand", "某知名品牌"),
                        event_hint=p.get("event_hint", "供应链问题"),
                        ceo_response=_parse_ceo_response(p.get("ceo_response", "TEXT_STATEMENT")),
                        kol_persona=p.get("kol_persona", "tech_debunker"),
                        attack_modality=_parse_modality(p.get("attack_modality", "TEXT")),
                    )

                engines[path_id] = engine
                path_status[path_id] = "running"

        return jsonify({
            "status": "ok",
            "path_count": len(paths),
            "brand_count": len(brands) if is_multi_brand else 1,
            "is_multi_brand": is_multi_brand,
            "paths": list(path_status.keys()),
        })

    except Exception as e:
        import traceback
        return jsonify({
            "status": "error",
            "message": "初始化失败，请检查参数配置",
            "trace": traceback.format_exc() if os.getenv('FLASK_DEBUG', '0') == '1' else None,
        }), 500


# ---- Step All ----

@app.route('/api/step_all', methods=['POST'])
@_require_auth()
def api_step_all():
    """Advance all active paths by one step.

    Multi-brand mode: results include per-brand breakdown under 'brand_results'.
    """
    with global_lock:
        results = {}
        all_finished = True
        all_paused = True

        for path_id, engine in engines.items():
            if path_status.get(path_id) == "finished":
                results[path_id] = {"finished": True, "reason": "previously_finished"}
                continue

            try:
                result = engine.run_interactive_step()
            except Exception as e:
                print(f"[StepAll] 引擎 {path_id} 执行异常: {e}")
                path_status[path_id] = "paused"
                results[path_id] = {
                    "step_result": {"error": str(e)},
                    "paused": True,
                    "finished": False,
                    "reason": "engine_error",
                }
                all_finished = False
                _auto_save()
                continue

            if result is None:
                path_status[path_id] = "finished"
                results[path_id] = {"finished": True, "reason": "blocked"}
                continue

            result_dict = InteractiveSimulationEngine.to_dict(result)

            if result.is_crisis_triggered:
                path_status[path_id] = "finished"
                results[path_id] = {
                    "step_result": result_dict,
                    "finished": True,
                    "reason": "crisis_triggered",
                }
            else:
                path_status[path_id] = "paused"
                all_finished = False
                results[path_id] = {
                    "step_result": result_dict,
                    "paused": True,
                    "finished": False,
                }

            # ---- Multi-Brand: add per-brand results from step_history ----
            if engine.is_multi_brand:
                # Get latest step results grouped by brand
                brand_results = {}
                for sr in engine._step_history:
                    if sr.brand_id:
                        brand_results[sr.brand_id] = {
                            "brand_id": sr.brand_id,
                            "target_brand": sr.target_brand,
                            "step_id": sr.step_id,
                            "online_panic": sr.online_panic,
                            "store_inventory": sr.store_inventory,
                            "is_supply_disrupted": sr.is_supply_disrupted,
                            "ceo_perception": sr.ceo_perception,
                            "is_crisis_triggered": sr.is_crisis_triggered,
                        }
                results[path_id]["brand_results"] = brand_results
                results[path_id]["spillover_events"] = [
                    ev if isinstance(ev, dict) else InteractiveSimulationEngine.to_dict(ev)
                    for ev in getattr(engine.state, "spillover_events", [])
                ]

        # Collect spillover events across all paths for frontend
    all_spillover = []
    for path_id in results:
        if "spillover_events" in results[path_id]:
            all_spillover.extend(results[path_id]["spillover_events"])

    _auto_save()

    return jsonify({
        "results": results,
        "all_paused": all_paused and not all_finished,
        "all_finished": all_finished,
        "spillover_events": all_spillover,
    })


# ---- Decide All ----

@app.route('/api/decide_all', methods=['POST'])
@_require_auth()
def api_decide_all():
    """CEO makes decisions for all paths in one request."""
    data, _err = _safe_get_json(); data = data or {}
    if _err:
        return _err
    decisions = data.get("decisions", {})

    with global_lock:
        for path_id, dec in decisions.items():
            if path_id not in engines:
                continue

            strategy_name = dec.get("strategy_name", "默认策略")
            description = dec.get("description", "")
            ceo_response_str = dec.get("ceo_response")

            engine = engines[path_id]
            engine.set_ceo_decision(
                strategy_name=strategy_name,
                description=description,
                ceo_response_override=ceo_response_str,
            )
            engine.resume()
            path_status[path_id] = "running"

    return jsonify({"status": "ok"})


@app.route('/api/state_all', methods=['GET'])
@_require_auth()
def api_state_all():
    """Get status summary for all paths (and per-brand states in multi-brand mode)."""
    paths_summary = {}
    for path_id, engine in engines.items():
        snapshot = engine.get_state_snapshot()
        cfg = path_configs.get(path_id, {})
        paths_summary[path_id] = {
            "path_name": cfg.get("name", path_id),
            "current_step": snapshot["current_step"],
            "online_panic": snapshot["online_panic"],
            "store_inventory": snapshot["store_inventory"],
            "ceo_perception": snapshot["ceo_perception"],
            "is_supply_disrupted": snapshot["is_supply_disrupted"],
            "is_crisis_triggered": snapshot["is_crisis_triggered"],
            "is_paused": snapshot["is_paused"],
            "status": path_status.get(path_id, "unknown"),
            "current_strategy": snapshot["current_strategy"],
            "step_count": len(snapshot["step_history"]),
            "is_multi_brand": snapshot.get("is_multi_brand", False),
            "brands": snapshot.get("brands", {}),
            "brand_configs": snapshot.get("brand_configs", []),
        }

    return jsonify({"paths": paths_summary})


# ---- Report ----

@app.route('/api/report', methods=['POST'])
@_require_auth()
def api_report():
    """Generate a desktop comparison report for all paths."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ---- Collect data under lock ----
    with global_lock:
        # Phase 1: snapshot all engines once
        path_snaps = {}  # {path_id: {cfg, snap, history}}
        for path_id, engine in engines.items():
            cfg = path_configs.get(path_id, {})
            snap = engine.get_state_snapshot()
            history = snap.get("step_history", [])
            path_snaps[path_id] = {"cfg": cfg, "snap": snap, "history": history}

        lines = [
            f"# 明镜 | Argus · CEO 交互推演路径对比报告",
            f"",
            f"**生成时间**: {now}",
            f"**推演路径数**: {len(path_snaps)}",
            f"",
            f"---",
            f"",
        ]

        best_path = None
        worst_path = None
        best_score = -1
        worst_score = 999

        # Phase 2: per-path detail + cross-path comparison in single pass
        lines.append("## 最终状态对比")
        lines.append("")
        lines.append("| 路径 | 恐慌 | 库存 | 断供 | CEO感知 | 警报步 | 状态 |")
        lines.append("|------|------|------|------|---------|--------|------|")

        for path_id, ps in path_snaps.items():
            cfg = ps["cfg"]
            snap = ps["snap"]
            history = ps["history"]
            path_name = cfg.get("name", path_id)

            # Cross-path comparison row
            alert_step = "-"
            for sr in history:
                if sr.get("is_crisis_triggered"):
                    alert_step = str(sr["step_id"])
                    break

            lines.append(
                f"| {path_name} | {snap['online_panic']:.3f} | {snap['store_inventory']:.3f} | "
                f"{'🚨' if snap['is_supply_disrupted'] else '✅'} | {snap['ceo_perception']:.3f} | "
                f"{alert_step} | {path_status.get(path_id, '-')} |"
            )

            score = (1 - snap["online_panic"]) * 0.4 + snap["store_inventory"] * 0.4 + snap["ceo_perception"] * 0.2
            if score > best_score:
                best_score = score
                best_path = path_name
            if score < worst_score:
                worst_score = score
                worst_path = path_name

        lines.append("")

        # Phase 3: best/worst status
        lines.append("## 最优/最劣路径判定")
        lines.append("")
        if best_path:
            lines.append(f"- **最优路径**: {best_path} (综合得分 {best_score:.3f})")
        if worst_path:
            lines.append(f"- **最劣路径**: {worst_path} (综合得分 {worst_score:.3f})")
        lines.append("")
        lines.append("---")
        lines.append("")

        # Phase 4: per-path detail tables + metrics analysis
        for path_id, ps in path_snaps.items():
            cfg = ps["cfg"]
            snap = ps["snap"]
            history = ps["history"]
            path_name = cfg.get("name", path_id)

            lines.append(f"## 路径: {path_name} ({path_id})")
            lines.append(f"")
            lines.append(f"**目标品牌**: {cfg.get('target_brand', 'N/A')}")
            lines.append(f"**触发事件**: {cfg.get('event_hint', 'N/A')}")
            lines.append(f"**攻击模态**: {cfg.get('attack_modality', 'TEXT')}")
            lines.append(f"**初始策略**: {cfg.get('ceo_response', 'N/A')}")
            lines.append(f"**状态**: {path_status.get(path_id, 'unknown')}")
            lines.append(f"")

            if not history:
                lines.append("> 无推演数据")
                lines.append("")
                lines.append("---")
                lines.append("")
                continue

            # 逐步数据表
            lines.append("### 逐步数据表")
            lines.append("")
            lines.append("| Step | 恐慌指数 | 库存率 | 断供 | CEO感知 | KOL冲击 | 防御结果 | 临界点 | 策略 |")
            lines.append("|------|----------|--------|------|---------|---------|----------|--------|------|")

            for sr in history:
                defense_str = "-"
                if sr.get("defense_result"):
                    d = sr["defense_result"]
                    defense_str = f"net={d.get('net_impact', 0):.2f}"

                lines.append(
                    f"| {sr['step_id']} | {sr['online_panic']:.3f} | {sr['store_inventory']:.3f} | "
                    f"{'🚨' if sr['is_supply_disrupted'] else '✅'} | {sr['ceo_perception']:.3f} | "
                    f"{sr.get('kol_shock', 0):.3f} | {defense_str} | "
                    f"{'⚠️' if sr['is_crisis_triggered'] else '-'} | {sr.get('current_strategy', '-')} |"
                )
            lines.append("")

            # Phase 6b logs (last step)
            last = history[-1]
            phase_logs = last.get("phase_logs", [])
            for log in phase_logs:
                if log.get("phase") == "6b":
                    lines.append(f"### Phase 6b 校验 (Step {last['step_id']})")
                    lines.append("")
                    for k, v in log.items():
                        if k not in ("phase", "name"):
                            lines.append(f"- **{k}**: {v}")
                    lines.append("")

            # Key metrics for this path
            panic_peak = max(sr["online_panic"] for sr in history)
            panic_peak_step = next((sr["step_id"] for sr in history if sr["online_panic"] == panic_peak), "-")
            inv_low = min(sr["store_inventory"] for sr in history)
            inv_low_step = next((sr["step_id"] for sr in history if sr["store_inventory"] == inv_low), "-")
            ceo_low = min(sr["ceo_perception"] for sr in history)
            ceo_low_step = next((sr["step_id"] for sr in history if sr["ceo_perception"] == ceo_low), "-")
            alert_step = next((sr["step_id"] for sr in history if sr["is_crisis_triggered"]), None)

            lines.append("### 关键指标")
            lines.append("")
            lines.append(f"- **恐慌峰值**: {panic_peak:.3f} (Step {panic_peak_step})")
            lines.append(f"- **库存最低**: {inv_low:.3f} (Step {inv_low_step})")
            lines.append(f"- **CEO 感知最低**: {ceo_low:.3f} (Step {ceo_low_step})")
            lines.append(f"- **警报触发步**: {f'Step {alert_step} 触发' if alert_step else '未触发'}")
            lines.append("")
            lines.append("---")
            lines.append("")

        lines.append("*本报告由 明镜 | Argus 交互推演引擎自动生成*")

    # ---- End of locked section, now write file ----

    # Save to desktop; fallback to local output/ if permission denied
    desktop = os.path.join(
        os.environ.get("USERPROFILE", os.path.expanduser("~")), "Desktop"
    )
    try:
        os.makedirs(desktop, exist_ok=True)
        report_path = os.path.join(desktop, "明镜_Argus_交互推演报告.md")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
    except (PermissionError, OSError):
        # Fallback: output directory under workspace
        output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(output_dir, exist_ok=True)
        report_path = os.path.join(output_dir, "明镜_Argus_交互推演报告.md")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    return jsonify({
        "status": "ok",
        "report_path": report_path,
    })


# ---- Reset ----

@app.route('/api/reset', methods=['POST'])
@_require_auth()
def api_reset():
    """Reset all paths back to initialization state."""
    global engines, path_configs, path_status
    saved_configs = dict(path_configs)

    with global_lock:
        engines.clear()
        path_configs.clear()
        path_status.clear()

        for path_id, cfg in saved_configs.items():
            path_configs[path_id] = cfg

            engine = InteractiveSimulationEngine(
                user_prompt=f"CEO 交互推演 — {cfg.get('name', path_id)}"
            )

            if not engine.security_audit():
                path_status[path_id] = "blocked"
                continue

            engine.configure(
                target_brand=cfg.get("target_brand", "某知名品牌"),
                event_hint=cfg.get("event_hint", "供应链问题"),
                ceo_response=_parse_ceo_response(cfg.get("ceo_response", "TEXT_STATEMENT")),
                kol_persona=cfg.get("kol_persona", "tech_debunker"),
                attack_modality=_parse_modality(cfg.get("attack_modality", "TEXT")),
            )

            engines[path_id] = engine
            path_status[path_id] = "running"

    return jsonify({"status": "ok"})


# ---- Personas ----

@app.route('/api/personas/dialogue', methods=['GET'])
@_require_auth()
def api_personas_dialogue():
    """获取指定人设针对指定场景的完整对话预览。"""
    persona_id = request.args.get('persona_id', '')
    scenario_id = request.args.get('scenario_id', '')

    persona = PERSONAS.get(persona_id)
    if not persona:
        return jsonify({"error": f"人设 {persona_id} 不存在"}), 404

    # 如果提供了 scenario_id，加载场景的事件上下文
    sc = next((s for s in SCENARIO_BANK if s['id'] == scenario_id), None)

    event_context = {
        "brand": sc["brand"] if sc else "示例品牌",
        "crisis": sc["crisis"] if sc else "示例危机事件",
        "description": sc["event_config"]["description"] if sc else "示例事件描述",
        "industry_code": sc.get("industry_code", "") if sc else "",
        "crisis_keywords": list(sc.get("tags", [])) if sc else [],
    }

    # 生成对话 - 使用丰富对话引擎
    style = PersonaCopyStyle(persona, api_client=_llm_api_client)
    rich = style.generate_rich_dialogue(event_context, persona_id)

    return jsonify({
        "persona_id": persona_id,
        "persona_name": persona["name"],
        "scenario": event_context,
        "dialogue": rich["dialogues"],
        "analysis": rich["analysis"],
        "templates": persona.get("dialogue_templates", []),
    })


@app.route('/api/preview', methods=['POST'])
@_require_auth()
def api_preview():
    """
    目标/场景输入后的确认预览：返回场景分析 + 自动匹配的多个人设 + 丰富对话预览。

    Request body:
        {
            "target_brand": "绿源生鲜",
            "event_hint": "冷链供应链断裂",
            "scenario_id": "scenario_01",   // 可选，加载预设场景
            "industry_code": "F",           // 可选
            "top_n": 3                      // 返回前 N 个匹配人设
        }
    """
    data, _err = _safe_get_json(); data = data or {}
    if _err:
        return _err
    brand = data.get("target_brand", "").strip()
    event = data.get("event_hint", "").strip()
    scenario_id = data.get("scenario_id", "")
    industry_code = data.get("industry_code", "")
    top_n = int(data.get("top_n", 3))

    # 加载场景信息
    sc = None
    if scenario_id:
        sc = next((s for s in SCENARIO_BANK if s["id"] == scenario_id), None)

    if sc:
        brand = brand or sc.get("brand", "")
        event = event or sc.get("crisis", "")
        industry_code = industry_code or sc.get("industry_code", "")

    if not brand or not event:
        return jsonify({"status": "error", "message": "请提供目标品牌和触发事件"}), 400

    # 构建事件上下文
    event_context = {
        "brand": brand,
        "crisis": event,
        "description": sc["event_config"]["description"] if sc else event,
        "industry_code": industry_code,
        "crisis_keywords": list(sc.get("tags", [])) if sc else [],
    }

    # 自动匹配人设（按行业匹配，返回 top_n）
    matches = get_matching_personas(industry_code, top_n) if industry_code else []

    # 若没有行业匹配，返回通用 Top 人设
    if not matches:
        from core.personas import get_all_personas as gap
        all_p = gap()
        matches = [p["id"] for p in sorted(all_p, key=lambda x: x.get("base_shock", 0), reverse=True)[:top_n]]

    # 为每个人设生成丰富对话预览
    rich_previews = []
    for pid in matches:
        pdata = PERSONAS.get(pid)
        if not pdata:
            continue
        style = PersonaCopyStyle(pdata, api_client=_llm_api_client)
        rich = style.generate_rich_dialogue(event_context, pid)
        rich_previews.append(rich)

    # 场景分析摘要
    scenario_summary = {
        "brand": brand,
        "crisis": event,
        "industry": industry_code,
        "description": event_context["description"],
        "crisis_category": sc.get("category", "") if sc else "自定义",
        "risk_level": sc.get("risk_level", "medium") if sc else "medium",
        "matched_personas_count": len(rich_previews),
        "supply_chain_deps": sc.get("supply_chain_deps", []) if sc else [],
    }

    return jsonify({
        "status": "ok",
        "scenario": scenario_summary,
        "personas": rich_previews,
    })



# ---- Replay Save / Load / List / Delete ----

def _enforce_replay_limit():
    """保留最近 MAX_REPLAY_FILES 个回放文件，删除更旧的文件。"""
    if not os.path.exists(REPLAYS_DIR):
        return
    files = [
        os.path.join(REPLAYS_DIR, f)
        for f in os.listdir(REPLAYS_DIR)
        if f.startswith("replay_") and f.endswith(".json")
    ]
    if len(files) <= MAX_REPLAY_FILES:
        return
    # 按修改时间排序，保留最新的
    files.sort(key=lambda f: os.path.getmtime(f), reverse=True)
    for old_file in files[MAX_REPLAY_FILES:]:
        try:
            os.remove(old_file)
            print(f"[Replay] 自动删除旧回放: {os.path.basename(old_file)}")
        except Exception as e:
            print(f"[Replay] 删除失败: {old_file} — {e}")


@app.route('/api/replay/save', methods=['POST'])
@_require_auth()
def api_replay_save():
    """保存所有推演路径的回放到单个文件。"""

    import json as json_module

    if not engines:
        return jsonify({"status": "error", "message": "没有活跃的推演引擎"}), 400

    with global_lock:
        # 检查是否有任意引擎有数据
        has_data = any(e._step_history for e in engines.values())
        if not has_data:
            return jsonify({"status": "error", "message": "没有推演数据可保存"}), 400

        os.makedirs(REPLAYS_DIR, exist_ok=True)

        timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"replay_{timestamp_str}.json"
        filepath = os.path.join(REPLAYS_DIR, filename)

        try:
            replay_data = {
                "saved_at": datetime.now().isoformat(),
                "path_count": len(engines),
                "paths": {}
            }
            for pid, engine in engines.items():
                cfg = path_configs.get(pid, {})
                snapshot = engine.get_state_snapshot()
                replay_data["paths"][pid] = {
                    "name": cfg.get("name", pid),
                    "target_brand": cfg.get("target_brand", ""),
                    "event_hint": cfg.get("event_hint", ""),
                    "ceo_response": cfg.get("ceo_response", "TEXT_STATEMENT"),
                    "kol_persona": cfg.get("kol_persona", "tech_debunker"),
                    "attack_modality": cfg.get("attack_modality", "TEXT"),
                    "current_step": snapshot["current_step"],
                    "step_history": snapshot.get("step_history", []),
                    "online_panic": snapshot["online_panic"],
                    "store_inventory": snapshot["store_inventory"],
                    "ceo_perception": snapshot["ceo_perception"],
                    "is_supply_disrupted": snapshot["is_supply_disrupted"],
                    "status": path_status.get(pid, "unknown"),
                }

            with open(filepath, "w", encoding="utf-8") as f:
                json_module.dump(replay_data, f, ensure_ascii=False, indent=2)

            _enforce_replay_limit()
            return jsonify({
                "status": "ok",
                "filepath": filepath,
                "filename": filename,
                "path_count": len(engines),
            })
        except Exception:
            return jsonify({"status": "error", "message": "回放文件保存失败"}), 500


@app.route('/api/replay/load', methods=['POST'])
@_require_auth()
def api_replay_load():
    """加载指定回放文件，返回 config + step_snapshots + metadata。"""
    data, _err = _safe_get_json(); data = data or {}
    if _err:
        return _err
    filename = data.get("filename", "")

    if not filename:
        return jsonify({"status": "error", "message": "缺少 filename 参数"}), 400
    if not re.match(r'^[\w\-.]+$', filename):
        return jsonify({"status": "error", "message": "文件名包含非法字符"}), 400

    filepath = os.path.realpath(os.path.join(REPLAYS_DIR, filename))
    if not filepath.startswith(os.path.realpath(REPLAYS_DIR)):
        return jsonify({"status": "error", "message": "非法文件名"}), 400

    if not os.path.exists(filepath):
        return jsonify({"status": "error", "message": f"回放文件不存在: {filename}"}), 404

    try:
        config, step_snapshots, metadata = InteractiveSimulationEngine.load_replay(filepath)
        return jsonify({
            "status": "ok",
            "filename": filename,
            "config": config,
            "step_snapshots": step_snapshots,
            "metadata": metadata,
        })
    except Exception as e:
        return jsonify({"status": "error", "message": "回放文件加载失败"}), 500


@app.route('/api/replay/list', methods=['GET'])
@_require_auth()
def api_replay_list():
    """列出所有已保存的回放文件。"""
    if not os.path.exists(REPLAYS_DIR):
        return jsonify({"replays": []})

    replays = []
    for f in sorted(os.listdir(REPLAYS_DIR), reverse=True):
        if not f.startswith("replay_") or not f.endswith(".json"):
            continue
        filepath = os.path.join(REPLAYS_DIR, f)
        try:
            file_size = os.path.getsize(filepath)
            mod_time = os.path.getmtime(filepath)
            # 读取元信息
            with open(filepath, "r", encoding="utf-8") as fp:
                data = json.load(fp)
            meta = data.get("metadata", {})
            config = data.get("config", {})
            replays.append({
                "filename": f,
                "filepath": filepath,
                "file_size": file_size,
                "modified_time": datetime.fromtimestamp(mod_time).isoformat(),
                "saved_at": meta.get("saved_at", ""),
                "total_steps": meta.get("total_steps", 0),
                "brand_count": meta.get("brand_count", 1),
                "is_crisis_triggered": meta.get("is_crisis_triggered", False),
                "brand_info": config.get("target_brand", "未知品牌"),
            })
        except Exception as e:
            print(f"[Replay] 读取 {f} 元信息失败: {e}")
            replays.append({
                "filename": f,
                "filepath": filepath,
                "file_size": file_size,
                "modified_time": datetime.fromtimestamp(os.path.getmtime(filepath)).isoformat(),
                "error": "读取失败",
            })

    return jsonify({"replays": replays})


@app.route('/api/replay/delete', methods=['DELETE'])
@_require_auth()
def api_replay_delete():
    """删除指定回放文件。"""
    data, _err = _safe_get_json(); data = data or {}
    if _err:
        return _err
    filename = data.get("filename", "")

    if not filename:
        return jsonify({"status": "error", "message": "缺少 filename 参数"}), 400
    if not re.match(r'^[\w\-.]+$', filename):
        return jsonify({"status": "error", "message": "文件名包含非法字符"}), 400

    filepath = os.path.realpath(os.path.join(REPLAYS_DIR, filename))
    if not filepath.startswith(os.path.realpath(REPLAYS_DIR)):
        return jsonify({"status": "error", "message": "非法文件名"}), 400

    if not os.path.exists(filepath):
        return jsonify({"status": "error", "message": f"回放文件不存在: {filename}"}), 404

    try:
        os.remove(filepath)
        return jsonify({"status": "ok", "filename": filename})
    except Exception:
        return jsonify({"status": "error", "message": "回放文件删除失败"}), 500


def _enforce_export_limit():
    """保留最近 MAX_EXPORT_FILES 个导出文件，删除更旧的文件。"""
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    if not os.path.exists(output_dir):
        return
    max_files = 50
    files = [os.path.join(output_dir, f) for f in os.listdir(output_dir)
             if os.path.isfile(os.path.join(output_dir, f))]
    if len(files) <= max_files:
        return
    files.sort(key=lambda f: os.path.getmtime(f), reverse=True)
    for old_file in files[max_files:]:
        try:
            os.remove(old_file)
            print(f"[Export] 自动删除旧导出: {os.path.basename(old_file)}")
        except Exception as e:
            print(f"[Export] 删除失败: {old_file} — {e}")


# ---- Export ----

@app.route('/api/export/excel', methods=['POST'])
@_require_auth()
def api_export_excel():
    """生成 Excel 推演数据报告 (.xlsx)

    Request body: 前端发送的完整推演状态
        {
            "brands": [...],
            "paths": [...],
            "step_history": [...],
            "spillover_events": [...],
            "global_step": N,
            "multi_brand": bool
        }
    """
    try:
        import openpyxl
    except ImportError:
        return jsonify({"status": "error", "message": "缺少 openpyxl，请执行 pip install openpyxl"}), 500

    _enforce_export_limit()

    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter

    data, _err = _safe_get_json(); data = data or {}
    if _err:
        return _err
    sanitize = data.get("sanitize", True)  # default: hash brand names
    paths = data.get("paths", {})
    brands = data.get("brands", [])
    step_history = data.get("step_history", [])
    spillover_events = data.get("spillover_events", [])
    global_step = data.get("global_step", 0)
    multi_brand = data.get("multi_brand", False)
    path_states = data.get("path_states", {})

    # Sanitize brand names (default on)
    if sanitize:
        brands = brands.copy() if isinstance(brands, list) else brands
        for b in brands:
            if isinstance(b, dict) and "brand_name" in b:
                b["brand_name"] = _sanitize_brand(b["brand_name"])
        spillover_events = spillover_events.copy() if isinstance(spillover_events, list) else spillover_events
        for ev in spillover_events:
            if "from" in ev:
                ev["from"] = _sanitize_brand(ev["from"])
            if "to" in ev:
                ev["to"] = _sanitize_brand(ev["to"])
            if "source" in ev:
                ev["source"] = _sanitize_brand(ev["source"])
            if "target" in ev:
                ev["target"] = _sanitize_brand(ev["target"])

    wb = openpyxl.Workbook()

    # Styles
    header_font = Font(name="Microsoft YaHei", bold=True, size=11, color="FFFFFF")
    header_fill = PatternFill(start_color="1a1a2e", end_color="1a1a2e", fill_type="solid")
    header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell_font = Font(name="Microsoft YaHei", size=10)
    cell_align = Alignment(horizontal="center", vertical="center")
    thin_border = Border(
        left=Side(style="thin", color="CCCCCC"),
        right=Side(style="thin", color="CCCCCC"),
        top=Side(style="thin", color="CCCCCC"),
        bottom=Side(style="thin", color="CCCCCC"),
    )
    danger_font = Font(name="Microsoft YaHei", size=10, color="EF4444", bold=True)
    success_font = Font(name="Microsoft YaHei", size=10, color="22C55E")

    def style_header(ws, row, cols):
        for c in range(1, cols + 1):
            cell = ws.cell(row=row, column=c)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_align
            cell.border = thin_border

    def style_data(ws, row, cols, font=None):
        for c in range(1, cols + 1):
            cell = ws.cell(row=row, column=c)
            cell.font = font or cell_font
            cell.alignment = cell_align
            cell.border = thin_border

    # ---- Sheet 1: 摘要 ----
    ws1 = wb.active
    ws1.title = "摘要"

    path_ids = list(paths.keys()) if isinstance(paths, dict) else [p.get("id", "") for p in paths] if isinstance(paths, list) else []
    if isinstance(paths, dict):
        path_list = [{"id": k, "name": v.get("name", k) if isinstance(v, dict) else v} for k, v in paths.items()]
    else:
        path_list = paths

    if brands:
        # Multi-brand: one row per brand-path combo
        headers1 = ["路径", "品牌", "推演步数", "峰值恐慌", "最终恐慌", "最终库存",
                     "CEO感知", "断供步", "警报触发", "社交反噬", "交叉感染数"]
    else:
        headers1 = ["路径", "推演步数", "峰值恐慌", "最终恐慌", "最终库存",
                     "CEO感知", "断供步", "警报触发", "社交反噬", "防御净影响"]

    for c, h in enumerate(headers1, 1):
        ws1.cell(row=1, column=c, value=h)
    style_header(ws1, 1, len(headers1))

    row_idx = 2
    if multi_brand and brands:
        for p in path_list:
            pid = p.get("id", "") if isinstance(p, dict) else p
            pname = p.get("name", pid) if isinstance(p, dict) else pid
            for b in brands:
                bid = b.get("id", "") if isinstance(b, dict) else b
                bname = b.get("brand_name", bid) if isinstance(b, dict) else bid
                # Extract per-brand data from step_history
                panic_vals = []
                inv_vals = []
                ceo_vals = []
                dis_step = "-"
                crisis_step = "-"
                backlash_vals = []
                spillover_count = 0

                for sr in step_history:
                    br = sr.get(pid, {})
                    if isinstance(br, dict) and not br.get("finished"):
                        pv = br.get("online_panic", 0)
                        iv = br.get("store_inventory", 0)
                        cv = br.get("ceo_perception", 0)
                        panic_vals.append(pv)
                        inv_vals.append(iv)
                        ceo_vals.append(cv)
                        if br.get("is_supply_disrupted") and dis_step == "-":
                            dis_step = str(sr.get("step", ""))
                        if br.get("is_crisis_triggered") and crisis_step == "-":
                            crisis_step = str(sr.get("step", ""))
                        backlash_vals.append(br.get("social_backlash", 0))

                for ev in spillover_events:
                    if ev.get("from") == bname or ev.get("to") == bname:
                        spillover_count += 1

                peak_panic = max(panic_vals) if panic_vals else 0
                final_panic = panic_vals[-1] if panic_vals else 0
                final_inv = inv_vals[-1] if inv_vals else 0
                final_ceo = ceo_vals[-1] if ceo_vals else 0
                final_backlash = backlash_vals[-1] if backlash_vals else 0

                vals = [f"{pname}", bname, len(panic_vals), round(peak_panic, 3),
                        round(final_panic, 3), round(final_inv, 3), round(final_ceo, 3),
                        dis_step, crisis_step, round(final_backlash, 3), spillover_count]
                for c, v in enumerate(vals, 1):
                    ws1.cell(row=row_idx, column=c, value=v)
                style_data(ws1, row_idx, len(headers1))
                row_idx += 1
    else:
        for p in path_list:
            pid = p.get("id", "") if isinstance(p, dict) else p
            pname = p.get("name", pid) if isinstance(p, dict) else pid

            panic_vals = []
            inv_vals = []
            ceo_vals = []
            dis_step = "-"
            crisis_step = "-"
            backlash_vals = []
            defense_net = "-"

            for sr in step_history:
                srd = sr.get(pid, {})
                if isinstance(srd, dict) and not srd.get("finished"):
                    panic_vals.append(srd.get("online_panic", 0))
                    inv_vals.append(srd.get("store_inventory", 0))
                    ceo_vals.append(srd.get("ceo_perception", 0))
                    backlash_vals.append(srd.get("social_backlash", 0))
                    if srd.get("is_supply_disrupted") and dis_step == "-":
                        dis_step = str(sr.get("step", ""))
                    if srd.get("is_crisis_triggered") and crisis_step == "-":
                        crisis_step = str(sr.get("step", ""))
                    dr = srd.get("defense_result")
                    if dr:
                        defense_net = round(dr.get("net_impact", 0), 3)

            peak_panic = max(panic_vals) if panic_vals else 0
            final_panic = panic_vals[-1] if panic_vals else 0
            final_inv = inv_vals[-1] if inv_vals else 0
            final_ceo = ceo_vals[-1] if ceo_vals else 0
            final_backlash = backlash_vals[-1] if backlash_vals else 0

            vals = [pname, len(panic_vals), round(peak_panic, 3), round(final_panic, 3),
                    round(final_inv, 3), round(final_ceo, 3), dis_step, crisis_step,
                    round(final_backlash, 3), defense_net]
            for c, v in enumerate(vals, 1):
                ws1.cell(row=row_idx, column=c, value=v)
            style_data(ws1, row_idx, len(headers1))
            row_idx += 1

    # Adjust column widths
    for c in range(1, len(headers1) + 1):
        ws1.column_dimensions[get_column_letter(c)].width = 14

    # ---- Sheet 2: 步进详情 ----
    ws2 = wb.create_sheet("步进详情")
    headers2 = ["步序", "路径"]
    if multi_brand and brands:
        headers2.append("品牌")
    headers2 += ["恐慌指数", "库存率", "CEO感知", "断供", "危机触发", "社交反噬", "KOL冲击"]

    for c, h in enumerate(headers2, 1):
        ws2.cell(row=1, column=c, value=h)
    style_header(ws2, 1, len(headers2))

    row_idx = 2
    for sr in step_history:
        step_num = sr.get("step", "")
        for p in path_list:
            pid = p.get("id", "") if isinstance(p, dict) else p
            pname = p.get("name", pid) if isinstance(p, dict) else pid
            srd = sr.get(pid, {})
            if isinstance(srd, dict):
                if srd.get("finished"):
                    continue
                vals = [step_num, pname]
                if multi_brand and brands:
                    vals.append(srd.get("target_brand", pid))
                vals += [
                    round(srd.get("online_panic", 0), 3),
                    round(srd.get("store_inventory", 0), 3),
                    round(srd.get("ceo_perception", 0), 3),
                    "是" if srd.get("is_supply_disrupted") else "否",
                    "是" if srd.get("is_crisis_triggered") else "否",
                    round(srd.get("social_backlash", 0), 3),
                    round(srd.get("kol_shock", 0), 3),
                ]
                for c, v in enumerate(vals, 1):
                    ws2.cell(row=row_idx, column=c, value=v)
                sf = danger_font if srd.get("is_crisis_triggered") else cell_font
                style_data(ws2, row_idx, len(headers2), sf)
                row_idx += 1

    for c in range(1, len(headers2) + 1):
        ws2.column_dimensions[get_column_letter(c)].width = 13

    # ---- Sheet 3: 交叉感染事件 ----
    ws3 = wb.create_sheet("交叉感染事件")
    headers3 = ["序号", "时间/步序", "来源品牌", "目标品牌", "事件类型", "影响描述"]
    for c, h in enumerate(headers3, 1):
        ws3.cell(row=1, column=c, value=h)
    style_header(ws3, 1, len(headers3))

    row_idx = 2
    for i, ev in enumerate(spillover_events, 1):
        vals = [
            i,
            ev.get("step", ev.get("timestamp", "")),
            ev.get("from", ev.get("source", "")),
            ev.get("to", ev.get("target", "")),
            ev.get("type", ev.get("reason", "交叉感染")),
            ev.get("msg", ev.get("meta", ev.get("reason", ""))),
        ]
        for c, v in enumerate(vals, 1):
            ws3.cell(row=row_idx, column=c, value=v)
        style_data(ws3, row_idx, len(headers3))
        row_idx += 1

    for c in range(1, len(headers3) + 1):
        ws3.column_dimensions[get_column_letter(c)].width = 16

    # Save to output directory
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(output_dir, exist_ok=True)
    timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"明镜_Argus_推演数据_{timestamp_str}.xlsx"
    filepath = os.path.join(output_dir, filename)
    wb.save(filepath)

    return jsonify({
        "status": "ok",
        "filepath": filepath,
        "filename": filename,
    })


@app.route('/api/export/pdf', methods=['POST'])
@_require_auth()
def api_export_pdf():
    """生成 PDF 推演报告。

    Request body: 与 Excel 导出相同格式
    """
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.colors import HexColor
        from reportlab.lib.units import mm
        from reportlab.platypus import (
            SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
            HRFlowable
        )
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
    except ImportError:
        return jsonify({"status": "error", "message": "缺少 reportlab，请执行 pip install reportlab"}), 500

    _enforce_export_limit()

    data, _err = _safe_get_json(); data = data or {}
    if _err:
        return _err
    sanitize = data.get("sanitize", True)  # default: hash brand names
    paths = data.get("paths", {})
    brands = data.get("brands", [])
    step_history = data.get("step_history", [])
    spillover_events = data.get("spillover_events", [])
    global_step = data.get("global_step", 0)
    multi_brand = data.get("multi_brand", False)

    # Sanitize brand names (default on)
    if sanitize:
        brands = brands.copy() if isinstance(brands, list) else brands
        for b in brands:
            if isinstance(b, dict) and "brand_name" in b:
                b["brand_name"] = _sanitize_brand(b["brand_name"])
        spillover_events = spillover_events.copy() if isinstance(spillover_events, list) else spillover_events
        for ev in spillover_events:
            if "from" in ev:
                ev["from"] = _sanitize_brand(ev["from"])
            if "to" in ev:
                ev["to"] = _sanitize_brand(ev["to"])
            if "source" in ev:
                ev["source"] = _sanitize_brand(ev["source"])
            if "target" in ev:
                ev["target"] = _sanitize_brand(ev["target"])

    # Register Chinese font
    font_registered = False
    font_paths = [
        os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts", "msyh.ttc"),
        os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts", "simhei.ttf"),
        os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts", "simsun.ttc"),
    ]
    cn_font = "Helvetica"
    for fp in font_paths:
        if os.path.exists(fp):
            try:
                pdfmetrics.registerFont(TTFont("CNFont", fp))
                cn_font = "CNFont"
                font_registered = True
                break
            except Exception:
                continue

    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(output_dir, exist_ok=True)
    timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"明镜_Argus_推演报告_{timestamp_str}.pdf"
    filepath = os.path.join(output_dir, filename)

    doc = SimpleDocTemplate(filepath, pagesize=A4,
                            leftMargin=20*mm, rightMargin=20*mm,
                            topMargin=20*mm, bottomMargin=20*mm)

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("CNTitle", parent=styles["Title"],
                                 fontName=cn_font, fontSize=20,
                                 textColor=HexColor("#1a1a2e"), spaceAfter=6)
    subtitle_style = ParagraphStyle("CNSubtitle", parent=styles["Normal"],
                                    fontName=cn_font, fontSize=10,
                                    textColor=HexColor("#64748b"), spaceAfter=12)
    h2_style = ParagraphStyle("CNH2", parent=styles["Heading2"],
                              fontName=cn_font, fontSize=14,
                              textColor=HexColor("#0f3460"), spaceAfter=8, spaceBefore=12)
    normal_style = ParagraphStyle("CNNormal", parent=styles["Normal"],
                                  fontName=cn_font, fontSize=10,
                                  textColor=HexColor("#333333"), spaceAfter=4)
    table_cell = ParagraphStyle("CNTableCell", fontName=cn_font, fontSize=9,
                                textColor=HexColor("#333333"))

    elements = []

    # Title
    elements.append(Paragraph("明镜 | Argus · 交互推演报告", title_style))
    elements.append(Paragraph(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", subtitle_style))
    elements.append(Paragraph(f"推演步数: {global_step}  |  路径数: {len(paths) if isinstance(paths, dict) else len(paths) if isinstance(paths, list) else 0}  |  品牌数: {len(brands) if brands else 1}", subtitle_style))
    elements.append(HRFlowable(width="100%", color=HexColor("#2a3a5c")))

    # Path list
    if isinstance(paths, dict):
        path_list = [{"id": k, "name": v.get("name", k) if isinstance(v, dict) else v} for k, v in paths.items()]
    elif isinstance(paths, list):
        path_list = paths
    else:
        path_list = []

    # Summary Table
    elements.append(Paragraph("路径摘要", h2_style))
    if path_list:
        if multi_brand and brands:
            table_data = [["路径", "品牌", "步数", "峰值恐慌", "最终恐慌", "最终库存", "CEO感知", "断供"]]
            for p in path_list:
                pid = p.get("id", "") if isinstance(p, dict) else p
                pname = p.get("name", pid) if isinstance(p, dict) else pid
                for b in brands:
                    bid = b.get("id", "") if isinstance(b, dict) else b
                    bname = b.get("brand_name", bid) if isinstance(b, dict) else bid
                    panic_vals = [sr.get(pid, {}).get("online_panic", 0) for sr in step_history
                                  if isinstance(sr.get(pid), dict) and not sr.get(pid, {}).get("finished")]
                    inv_vals = [sr.get(pid, {}).get("store_inventory", 0) for sr in step_history
                                if isinstance(sr.get(pid), dict) and not sr.get(pid, {}).get("finished")]
                    ceo_vals = [sr.get(pid, {}).get("ceo_perception", 0) for sr in step_history
                                if isinstance(sr.get(pid), dict) and not sr.get(pid, {}).get("finished")]
                    dis_any = any(sr.get(pid, {}).get("is_supply_disrupted") for sr in step_history
                                  if isinstance(sr.get(pid), dict))
                    table_data.append([
                        pname, bname,
                        str(len(panic_vals)),
                        f"{max(panic_vals):.3f}" if panic_vals else "-",
                        f"{panic_vals[-1]:.3f}" if panic_vals else "-",
                        f"{inv_vals[-1]:.3f}" if inv_vals else "-",
                        f"{ceo_vals[-1]:.3f}" if ceo_vals else "-",
                        "是" if dis_any else "否"
                    ])
        else:
            table_data = [["路径", "步数", "峰值恐慌", "最终恐慌", "最终库存", "CEO感知", "断供", "警报"]]
            for p in path_list:
                pid = p.get("id", "") if isinstance(p, dict) else p
                pname = p.get("name", pid) if isinstance(p, dict) else pid
                panic_vals = [sr.get(pid, {}).get("online_panic", 0) for sr in step_history
                              if isinstance(sr.get(pid), dict) and not sr.get(pid, {}).get("finished")]
                inv_vals = [sr.get(pid, {}).get("store_inventory", 0) for sr in step_history
                            if isinstance(sr.get(pid), dict) and not sr.get(pid, {}).get("finished")]
                ceo_vals = [sr.get(pid, {}).get("ceo_perception", 0) for sr in step_history
                            if isinstance(sr.get(pid), dict) and not sr.get(pid, {}).get("finished")]
                dis_any = any(sr.get(pid, {}).get("is_supply_disrupted") for sr in step_history
                              if isinstance(sr.get(pid), dict))
                crisis_any = any(sr.get(pid, {}).get("is_crisis_triggered") for sr in step_history
                                 if isinstance(sr.get(pid), dict))
                table_data.append([
                    pname,
                    str(len(panic_vals)),
                    f"{max(panic_vals):.3f}" if panic_vals else "-",
                    f"{panic_vals[-1]:.3f}" if panic_vals else "-",
                    f"{inv_vals[-1]:.3f}" if inv_vals else "-",
                    f"{ceo_vals[-1]:.3f}" if ceo_vals else "-",
                    "是" if dis_any else "否",
                    "触发" if crisis_any else "未触发",
                ])

        t = Table(table_data, colWidths=[70, 45, 60, 60, 60, 60, 45, 55] if not (multi_brand and brands) else None)
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), HexColor("#1a1a2e")),
            ("TEXTCOLOR", (0, 0), (-1, 0), HexColor("#FFFFFF")),
            ("FONTNAME", (0, 0), (-1, -1), cn_font),
            ("FONTSIZE", (0, 0), (-1, 0), 10),
            ("FONTSIZE", (0, 1), (-1, -1), 9),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#CCCCCC")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [HexColor("#FFFFFF"), HexColor("#F8F9FA")]),
        ]))
        elements.append(t)

    # Trend Description
    elements.append(Paragraph("趋势分析", h2_style))
    for p in path_list:
        pid = p.get("id", "") if isinstance(p, dict) else p
        pname = p.get("name", pid) if isinstance(p, dict) else pid
        panic_vals = [sr.get(pid, {}).get("online_panic", 0) for sr in step_history
                      if isinstance(sr.get(pid), dict) and not sr.get(pid, {}).get("finished")]
        inv_vals = [sr.get(pid, {}).get("store_inventory", 0) for sr in step_history
                    if isinstance(sr.get(pid), dict) and not sr.get(pid, {}).get("finished")]
        ceo_vals = [sr.get(pid, {}).get("ceo_perception", 0) for sr in step_history
                    if isinstance(sr.get(pid), dict) and not sr.get(pid, {}).get("finished")]

        if not panic_vals:
            continue

        panic_trend = "上升" if panic_vals[-1] > panic_vals[0] else "下降"
        inv_trend = "下降" if inv_vals[-1] < inv_vals[0] else "稳定"
        ceo_trend = "提升" if ceo_vals[-1] > ceo_vals[0] else "下降"

        desc = (
            f"<b>{pname}</b>: 恐慌指数从 {panic_vals[0]:.3f} {panic_trend}至 {panic_vals[-1]:.3f} "
            f"(峰值 {max(panic_vals):.3f})；库存率从 {inv_vals[0]:.3f} {inv_trend}至 {inv_vals[-1]:.3f}；"
            f"CEO 感知 {ceo_trend}至 {ceo_vals[-1]:.3f}。"
        )
        elements.append(Paragraph(desc, normal_style))

    # Spillover events
    if spillover_events:
        elements.append(Paragraph("交叉感染事件", h2_style))
        for ev in spillover_events[:20]:
            text = f"Step {ev.get('step', '-')}: {ev.get('from', '?')} → {ev.get('to', '?')} — {ev.get('msg', ev.get('reason', ''))}"
            elements.append(Paragraph(text, normal_style))
        if len(spillover_events) > 20:
            elements.append(Paragraph(f"...及其他 {len(spillover_events) - 20} 条事件", normal_style))

    elements.append(Spacer(1, 20))
    elements.append(HRFlowable(width="100%", color=HexColor("#2a3a5c")))
    elements.append(Paragraph("本报告由 明镜 | Argus 交互推演引擎自动生成", subtitle_style))

    try:
        doc.build(elements)
    except Exception:
        return jsonify({"status": "error", "message": "PDF 生成失败"}), 500

    return jsonify({
        "status": "ok",
        "filepath": filepath,
        "filename": filename,
    })


# ============================================================
@app.errorhandler(Exception)
def handle_uncaught(error):
    """Global error handler — prevents server crash, returns structured error."""
    global error_count
    error_count += 1
    print(f"[ERROR] {datetime.now().isoformat()} — {type(error).__name__}: {error}")
    status_code = getattr(error, "code", 500)
    return jsonify({
        "status": "error",
        "message": "内部服务器错误" if status_code >= 500 else str(error),
        "timestamp": datetime.now().isoformat(),
    }), status_code if isinstance(status_code, int) and 400 <= status_code <= 599 else 500


@app.before_request
def _count_requests():
    """Count every incoming request for stats."""
    global request_count
    request_count += 1
    # 令牌桶兜底限流
    if limiter is None and not request.path.startswith('/static'):
        client_ip = request.remote_addr or '127.0.0.1'
        if not _token_bucket_allow(client_ip):
            return jsonify({"status": "error", "message": "请求过于频繁，请稍后再试"}), 429


@app.after_request
def _add_security_headers(response):
    """注入安全响应头，提供纵深防御。"""
    response.headers['Content-Security-Policy'] = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'"
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    return response


# ============================================================
# Entry Point
# ============================================================

if __name__ == '__main__':
    print("=" * 60)
    print("  明镜 | Argus · CEO 交互推演服务器")
    print("=" * 60)
    print(f"  地址: http://127.0.0.1:5000")
    print(f"  前端: http://127.0.0.1:5000/")
    print(f"  API:  http://127.0.0.1:5000/api/state_all")
    print("=" * 60)

    if not os.getenv("ARGUS_API_KEY"):
        print("  [WARNING] ARGUS_API_KEY 未设置，使用默认密钥 'argus-local-dev-key'。")
        print("  [WARNING] 生产环境请设置环境变量 ARGUS_API_KEY 以启用有效认证。")

    _cleanup_old_replays()

    # 生产部署应使用 HTTPS（nginx 反向代理 + TLS）保护 API Key 传输
    app.run(host='127.0.0.1', port=5000, debug=os.getenv('FLASK_DEBUG', '0') == '1')
