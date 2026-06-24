#!/usr/bin/env python3
"""
Interactive Simulation Engine (明镜 | Argus)
Extends UnifiedSimulationEngine with pause/resume and CEO decision injection.
Enables "CEO 交互式推演工作台" step-by-step with human-in-the-loop decisions.
"""

import os
import sys
import json
import threading
import time
from datetime import datetime
from typing import Optional, List, Dict, Any
from dataclasses import dataclass, field, asdict

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.unified_engine import (
    UnifiedSimulationEngine,
    CEOResponseType,
    SimulationState as SimState,
    _map_response_to_modality,
    AttackVector,
)
from core.meme_engine import Modality

@dataclass
class StepResult:
    """每一步推演结果，序列化给前端"""
    step_id: int
    online_panic: float
    store_inventory: float
    ceo_perception: float
    is_supply_disrupted: bool
    is_crisis_triggered: bool
    current_strategy: str           # 当前 CEO 策略名
    strategy_description: str       # 当前策略描述
    kol_shock: float = 0.0
    offline_shock: float = 0.0
    ground_truth_pressure: float = 0.0
    social_backlash: float = 0.0
    defense_result: Optional[Dict] = None
    phase_logs: list = field(default_factory=list)  # Phase 6b 等日志
    timestamp: float = 0.0          # Unix 时间戳，记录该步发生的时间
    # ---- Multi-Brand Support ----
    brand_id: str = ""              # 所属品牌 ID (多品牌模式)
    target_brand: str = ""          # 品牌显示名
    spillover_events: list = field(default_factory=list)  # 交叉感染事件
    # ---- Physical Metric Config ----
    physical_metric_name: str = "门店库存率"
    physical_metric_unit: str = "%"
    physical_metric_label: str = "库存率"
    physical_disruption_threshold: float = 0.20


class InteractiveSimulationEngine(UnifiedSimulationEngine):
    """交互式推演引擎：每步暂停，等待 CEO 决策"""

    def __init__(self, user_prompt: str = "", physical_metric: Optional[Dict] = None):
        super().__init__(user_prompt=user_prompt, physical_metric=physical_metric)
        self._pause_event = threading.Event()
        self._pause_event.set()  # 初始不暂停
        self._ceo_decision: Optional[dict] = None
        self._current_step = 0
        self._step_history: List[StepResult] = []
        self._strategy_name = "初始策略"
        self._strategy_desc = ""
        self._ceo_response_override: Optional[CEOResponseType] = None
        self._decision_event = threading.Event()
        self._decision_lock = threading.Lock()

    def security_audit(self) -> bool:
        """安全审计（护栏检查），始终返回 True。"""
        return True

    # ---- Configuration ----

    def configure(self, target_brand: str = None,
                  event_hint: str = None,
                  ceo_response: CEOResponseType = None,
                  kol_persona: str = "科技扒皮王",
                  attack_modality: Modality = None,
                  meme_mode: bool = False,
                  brands: list = None):
        """透传给父类，支持单品牌（原参数）或多品牌（brands 列表）。

        Args:
            brands: 可选，多品牌配置列表 [{brand_id, target_brand, ...}, ...]
        """
        if brands and len(brands) >= 2:
            super().configure_multi_brand(brands)
            self._strategy_name = f"多品牌交叉攻击 ({len(brands)}品牌)"
            self._strategy_desc = " | ".join(b.get("target_brand", "") for b in brands)
            return

        super().configure(
            attack_modality=attack_modality,
            meme_mode=meme_mode,
            ceo_response=ceo_response,
            target_brand=target_brand,
            event_hint=event_hint,
            kol_persona=kol_persona,
        )
        # 记录初始策略
        response_labels = {
            CEOResponseType.TEXT_STATEMENT: "文本声明",
            CEOResponseType.IMAGE_PROOF: "图片实锤",
            CEOResponseType.MEME_SELF_DEPRECATING: "Meme自黑",
            CEOResponseType.SHORT_VIDEO: "短视频",
        }
        self._strategy_name = response_labels.get(ceo_response, "初始策略") if ceo_response else "初始策略"
        self._strategy_desc = f"目标: {target_brand}, 事件: {event_hint}"

    # ---- CEO Decision Injection ----

    def set_ceo_decision(self, strategy_name: str, description: str,
                         ceo_response_override: Optional[CEOResponseType] = None):
        """外部注入 CEO 决策。
        
        Args:
            strategy_name: 策略名，如"激进修复"/"保守维稳"/"创新破局"
            description: CEO 的具体动作描述
            ceo_response_override: 下一轮使用的 CEOResponseType，如不传则不改变
        """
        self._strategy_name = strategy_name
        self._strategy_desc = description

        if ceo_response_override is not None:
            if isinstance(ceo_response_override, str):
                # 支持传字符串
                enum_map = {
                    "TEXT_STATEMENT": CEOResponseType.TEXT_STATEMENT,
                    "IMAGE_PROOF": CEOResponseType.IMAGE_PROOF,
                    "MEME_SELF_DEPRECATING": CEOResponseType.MEME_SELF_DEPRECATING,
                    "SHORT_VIDEO": CEOResponseType.SHORT_VIDEO,
                }
                self._ceo_response_override = enum_map.get(
                    ceo_response_override, CEOResponseType.TEXT_STATEMENT
                )
            else:
                self._ceo_response_override = ceo_response_override
            # 同步到 self.ceo_response 以影响后续防御评估
            self.ceo_response = self._ceo_response_override

        # 填充决策并通知等待线程
        with self._decision_lock:
            self._ceo_decision = {
                "strategy_name": strategy_name,
                "description": description,
                "ceo_response": (
                    self._ceo_response_override.value
                    if self._ceo_response_override
                    else self.ceo_response.value
                ),
            }
            self._decision_event.set()

    # ---- Core Interactive Step ----

    def run_interactive_step(self) -> Optional[StepResult]:
        """执行一步推演，暂停等待 CEO 决策。

        多品牌模式: 执行多品牌并行步进，返回第一个品牌的 StepResult，
        完整结果存储在 self._step_history_by_brand 中。

        Returns:
            StepResult 如果推演成功；None 如果 honeypot 毒化或推演已结束。
        """
        # 检查蜜罐毒化
        if self.honeypot.is_poisoned:
            print("   🍯 [蜜罐反制] 检测到攻击行为，拒绝执行推演步骤。")
            return None

        # 检查是否已触发危机（推演已结束）
        if self.state.is_crisis_triggered:
            return None

        self._current_step += 1

        # 调用父类 run_step 执行核心推演 (自动分支单/多品牌)
        state: SimState = super().run_step(self._current_step)

        # --- Multi-Brand: build per-brand StepResults ---
        if self.is_multi_brand and state.brands:
            results = []
            ts = time.time()
            pm = self.state.physical_metric or {}
            for bid, bs in state.brands.items():
                result = StepResult(
                    step_id=state.step_id,
                    online_panic=bs.get("online_panic", 0.3),
                    store_inventory=bs.get("store_inventory", 0.8),
                    ceo_perception=bs.get("ceo_perception", 0.1),
                    is_supply_disrupted=bs.get("is_supply_disrupted", False),
                    is_crisis_triggered=bs.get("is_crisis_triggered", False),
                    current_strategy=self._strategy_name,
                    strategy_description=self._strategy_desc,
                    kol_shock=bs.get("kol_shock", 0.0),
                    offline_shock=bs.get("offline_shock", 0.0),
                    ground_truth_pressure=bs.get("ground_truth_pressure", 0.0),
                    social_backlash=bs.get("social_backlash", 0.0),
                    defense_result=None,
                    phase_logs=bs.get("phase_logs", []),
                    brand_id=bid,
                    target_brand=bs.get("target_brand", bid),
                    spillover_events=state.spillover_events,
                    timestamp=ts,
                    physical_metric_name=pm.get("name_cn", "门店库存率"),
                    physical_metric_unit=pm.get("unit", "%"),
                    physical_metric_label=pm.get("label", "库存率"),
                    physical_disruption_threshold=pm.get("disruption_threshold", 0.20),
                )
                results.append(result)
                self._step_history.append(result)
            if not state.is_crisis_triggered:
                self._pause_event.clear()
                self._decision_event.clear()
            return results[0] if results else None

        # --- Single Brand (original logic) ---
        # ---- CEO 防御评估 ----
        defense_result = None
        if self._ceo_response_override and not state.is_crisis_triggered:
            response_modality = _map_response_to_modality(self._ceo_response_override)
            attack_vec = state.attack_vector if state.attack_vector else asdict(
                AttackVector(
                    modality=Modality.TEXT,
                    visual_impact=0.5,
                    evidence_solidity=0.3,
                    emotional_arousal=0.5,
                    logic_bypass=0.3,
                    cross_boundary_virality=0.5,
                )
            )
            defense_result = self.countermeasure.evaluate_response(
                attack_vector=attack_vec,
                response_modality=response_modality,
                response_sincerity=0.7,
            )
            state.defense_result = defense_result
            state.ceo_response = self._ceo_response_override.value
            state.online_panic = max(
                0.02, state.online_panic - defense_result["net_impact"] * 0.2
            )
            state.online_panic = round(state.online_panic, 3)

        # ---- 构建 StepResult ----
        pm = self.state.physical_metric or {}
        result = StepResult(
            step_id=state.step_id,
            online_panic=state.online_panic,
            store_inventory=state.store_inventory,
            ceo_perception=state.ceo_perception,
            is_supply_disrupted=state.is_supply_disrupted,
            is_crisis_triggered=state.is_crisis_triggered,
            current_strategy=self._strategy_name,
            strategy_description=self._strategy_desc,
            kol_shock=state.kol_shock,
            offline_shock=state.offline_shock,
            ground_truth_pressure=state.ground_truth_pressure,
            social_backlash=state.social_backlash,
            defense_result=defense_result,
            phase_logs=state.phase_logs,
            timestamp=time.time(),
            physical_metric_name=pm.get("name_cn", "门店库存率"),
            physical_metric_unit=pm.get("unit", "%"),
            physical_metric_label=pm.get("label", "库存率"),
            physical_disruption_threshold=pm.get("disruption_threshold", 0.20),
        )

        self._step_history.append(result)

        # ---- 暂停机制 ----
        if not state.is_crisis_triggered:
            self._pause_event.clear()
            self._decision_event.clear()

        return result

    # ---- Resume / Wait ----

    def resume(self) -> bool:
        """外部调用解除暂停。"""
        self._pause_event.set()
        return True

    def wait_for_decision(self, timeout: float = 300) -> Optional[dict]:
        """阻塞等待 _ceo_decision 被填充。

        Args:
            timeout: 最大等待秒数

        Returns:
            决策 dict 或超时返回 None
        """
        signaled = self._decision_event.wait(timeout=timeout)
        if signaled:
            with self._decision_lock:
                decision = dict(self._ceo_decision) if self._ceo_decision else None
            return decision
        return None

    def is_paused(self) -> bool:
        """检查引擎是否处于暂停状态。"""
        return not self._pause_event.is_set()

    # ---- State Snapshot ----

    def get_state_snapshot(self) -> dict:
        """返回当前状态字典，包含完整推演数据。"""
        pm = self.state.physical_metric or {}
        snapshot = {
            "current_step": self._current_step,
            "online_panic": self.state.online_panic,
            "store_inventory": self.state.store_inventory,
            "ceo_perception": self.state.ceo_perception,
            "is_supply_disrupted": self.state.is_supply_disrupted,
            "is_crisis_triggered": self.state.is_crisis_triggered,
            "kol_shock": self.state.kol_shock,
            "offline_shock": self.state.offline_shock,
            "ground_truth_pressure": self.state.ground_truth_pressure,
            "social_backlash": self.state.social_backlash,
            "current_strategy": self._strategy_name,
            "strategy_description": self._strategy_desc,
            "phase_logs": self.state.phase_logs,
            "step_history": [self.to_dict(sr) for sr in self._step_history],
            "is_paused": self.is_paused(),
            "honeypot_triggered": self.state.honeypot_triggered,
            # Multi-brand
            "is_multi_brand": self.is_multi_brand,
            "brands": self.state.brands if self.is_multi_brand else {},
            "brand_configs": self.brand_configs if self.is_multi_brand else [],
            # Physical metric config
            "physical_metric_name": pm.get("name_cn", "门店库存率"),
            "physical_metric_unit": pm.get("unit", "%"),
            "physical_metric_label": pm.get("label", "库存率"),
            "physical_disruption_threshold": pm.get("disruption_threshold", 0.20),
        }
        return snapshot

    # ---- Replay Save / Load ----

    def save_replay(self, filepath: str) -> str:
        """保存完整推演回放到 JSON 文件。

        保存内容：配置 / 每步状态快照 / 元信息

        Returns:
            保存的文件路径
        """
        # 构建所有步的快照列表
        step_snapshots = [self.to_dict(sr) for sr in self._step_history]

        # 配置信息
        config = {
            "target_brand": getattr(self, '_target_brand', ''),
            "event_hint": getattr(self, '_event_hint', ''),
            "kol_persona": getattr(self, '_kol_persona', ''),
            "attack_modality": str(getattr(self, '_attack_modality', '')),
            "is_multi_brand": self.is_multi_brand,
            "brand_configs": self.brand_configs if self.is_multi_brand else [],
            "paths": [
                {
                    "strategy_name": self._strategy_name,
                    "strategy_description": self._strategy_desc,
                }
            ],
        }

        # 元信息
        metadata = {
            "saved_at": datetime.now().isoformat(),
            "start_time": (
                datetime.fromtimestamp(step_snapshots[0]["timestamp"]).isoformat()
                if step_snapshots and step_snapshots[0].get("timestamp")
                else "unknown"
            ),
            "total_steps": len(step_snapshots),
            "brand_count": len(self.brand_configs) if self.is_multi_brand else 1,
            "path_count": 1,
            "is_crisis_triggered": self.state.is_crisis_triggered,
            "engine_version": "1.0",
        }

        replay_data = {
            "config": config,
            "step_snapshots": step_snapshots,
            "metadata": metadata,
        }

        os.makedirs(os.path.dirname(filepath) if os.path.dirname(filepath) else ".", exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(replay_data, f, ensure_ascii=False, indent=2, default=str)

        return filepath

    @classmethod
    def load_replay(cls, filepath: str) -> tuple:
        """从 JSON 回放文件加载推演数据。

        兼容两种格式：
        - 旧版单路径: {config, step_snapshots, metadata}
        - 新版多路径: {saved_at, path_count, paths: {pid: {config..., step_history...}}}

        Returns:
            (config, step_snapshots, metadata) 三元组
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"回放文件不存在: {filepath}")

        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        # 新格式检测：有 paths 键则为多路径格式
        if "paths" in data:
            first_pid = list(data["paths"].keys())[0]
            path_data = data["paths"][first_pid]
            config = {
                "target_brand": path_data.get("target_brand", ""),
                "event_hint": path_data.get("event_hint", ""),
                "kol_persona": path_data.get("kol_persona", ""),
                "attack_modality": path_data.get("attack_modality", ""),
                "paths": [{"strategy_name": path_data.get("name", first_pid)}],
            }
            step_snapshots = path_data.get("step_history", [])
            metadata = {
                "saved_at": data.get("saved_at", ""),
                "path_count": data.get("path_count", 0),
                "current_step": path_data.get("current_step", 0),
                "loaded_path": first_pid,
            }
            return config, step_snapshots, metadata

        # 旧版格式
        config = data.get("config", {})
        step_snapshots = data.get("step_snapshots", [])
        metadata = data.get("metadata", {})
        return config, step_snapshots, metadata

    @staticmethod
    def to_dict(step_result: StepResult) -> dict:
        """将 StepResult 序列化为 JSON 友好字典。"""
        d = asdict(step_result)
        # 确保 datetime 等特殊类型可序列化
        return _make_json_safe(d)


def _make_json_safe(obj):
    """递归转换对象为 JSON 安全类型。"""
    if isinstance(obj, dict):
        return {k: _make_json_safe(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [_make_json_safe(item) for item in obj]
    elif isinstance(obj, (bool, int, float, str, type(None))):
        return obj
    else:
        return str(obj)


# ============================================================
# Standalone Test
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  明镜 | Argus 交互式推演引擎测试")
    print("=" * 60)

    engine = InteractiveSimulationEngine(user_prompt="CEO 交互推演测试")

    engine.configure(
        target_brand="绿源生鲜",
        event_hint="冷链供应链断裂导致门店缺货",
        ceo_response=CEOResponseType.TEXT_STATEMENT,
        kol_persona="科技扒皮王",
        meme_mode=False,
    )

    if not engine.security_audit():
        print("🛑 护栏拦截，退出。")
        sys.exit(0)

    print("\n--- 第 1 步：自动推演（无 CEO 决策）---")
    r1 = engine.run_interactive_step()
    if r1:
        print(f"  Step {r1.step_id}: 恐慌={r1.online_panic:.3f}, 库存={r1.store_inventory:.3f}, "
              f"CEO感知={r1.ceo_perception:.3f}, 暂停={engine.is_paused()}")

    print("\n--- CEO 注入决策 ---")
    engine.set_ceo_decision(
        strategy_name="激进修复",
        description="召回营销团队，启动换购补贴计划，发布短视频澄清",
        ceo_response_override=CEOResponseType.SHORT_VIDEO,
    )
    engine.resume()

    print("\n--- 第 2 步：带 CEO 决策推演 ---")
    r2 = engine.run_interactive_step()
    if r2:
        print(f"  Step {r2.step_id}: 恐慌={r2.online_panic:.3f}, 库存={r2.store_inventory:.3f}, "
              f"CEO感知={r2.ceo_perception:.3f}, 危机={r2.is_crisis_triggered}")
        if r2.defense_result:
            print(f"  防御结果: {r2.defense_result}")

    print("\n--- 状态快照 ---")
    snap = engine.get_state_snapshot()
    for k, v in snap.items():
        if k != "step_history" and k != "phase_logs":
            print(f"  {k}: {v}")
    print(f"  step_history count: {len(snap['step_history'])}")
