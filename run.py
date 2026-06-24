#!/usr/bin/env python3
# Copyright © 2026. All rights reserved.
# 本软件为闭源商用软件，未经授权不得复制、分发或修改。
"""
明镜 | Argus 统一入口 — 多层耦合危机推演系统

用法:
    python run.py          # 交互式菜单
    python run.py --help   # 查看帮助
"""

__version__ = "1.0.0"

import os
import sys

# Ensure source directory is on path
SOURCE_DIR = os.path.dirname(os.path.abspath(__file__))
CORE_DIR = os.path.join(SOURCE_DIR, "core")
WEB_DIR = os.path.join(SOURCE_DIR, "web")
sys.path.insert(0, SOURCE_DIR)


# ============================================================
# Dependency Check
# ============================================================

def check_dependencies() -> bool:
    """Check that essential dependencies are available."""
    missing = []
    try:
        import numpy  # noqa: F401
    except ImportError:
        missing.append("numpy")

    if missing:
        print(f"[警告] 缺少依赖: {', '.join(missing)}")
        print(f"        请运行: pip install {' '.join(missing)}")
        return False
    return True


# ============================================================
# System Status
# ============================================================

def show_status():
    """Display system status summary."""
    api_key = os.environ.get("OPENAI_API_KEY", "")
    has_api = bool(api_key and api_key.strip())
    base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")

    modules = []
    for m in ["unified_engine.py", "master_scheduler.py",
              "meme_engine.py", "guardrail_honeypot.py", "calibration_engine.py"]:
        if os.path.exists(os.path.join(CORE_DIR, m)):
            modules.append(m.replace(".py", ""))

    desktop = os.path.join(os.environ.get("USERPROFILE", ""), "Desktop")
    last_report = ""
    for fname in ["明镜_Argus_推演报告.md", "明镜_Argus_批量报告.md"]:
        rp = os.path.join(desktop, fname)
        if os.path.exists(rp):
            last_report = rp
            break

    print("╔" + "═" * 58 + "╗")
    print("║" + "  明镜 | Argus  系统状态".center(48) + "║")
    print("╠" + "═" * 58 + "╣")
    api_label = "真实 API (gpt-4o-mini)" if has_api else "模拟模式 (Mock)"
    print(f"║  API 模式      : {api_label:<34}║")
    print(f"║  API Base URL  : {base_url:<34}║")
    print(f"║  可用模块 ({len(modules):<2})   : {', '.join(modules):<34}║")
    if last_report:
        print(f"║  上次报告      : ...{last_report[-40:]:<34}║")
    else:
        print(f"║  上次报告      : (无){'':<34}║")
    print("╚" + "═" * 58 + "╝")
    print()


# ============================================================
# Menu Handlers
# ============================================================

def menu_web():
    """[1] Launch Web visualization."""
    html_path = os.path.join(WEB_DIR, "simulation.html")
    if not os.path.exists(html_path):
        print(f"[错误] 文件不存在: {html_path}")
        print("        请确保 web/simulation.html 存在于源目录下。")
        return
    print(f"正在使用默认浏览器打开: {html_path}")
    try:
        os.startfile(html_path)
    except Exception as e:
        print(f"[错误] 无法打开浏览器: {e}")
        print(f"        请手动打开: {html_path}")


def menu_cli():
    """[2] Interactive CLI simulation mode."""
    try:
        from core.unified_engine import UnifiedSimulationEngine, CEOResponseType
    except ImportError as e:
        print(f"[错误] 无法加载 unified_engine: {e}")
        return

    print("\n--- 命令行推演参数配置 ---")
    brand = input("  目标品牌名 (默认: 绿源生鲜): ").strip() or "绿源生鲜"
    event = input("  触发事件 (默认: 冷链供应链断裂导致门店缺货): ").strip()
    event = event or "冷链供应链断裂导致门店缺货"

    steps_str = input("  推演步数 (默认: 5): ").strip()
    try:
        steps = int(steps_str) if steps_str else 5
    except ValueError:
        steps = 5

    kol = input("  KOL 人设 [1]科技扒皮王 [2]数码老法师 (默认: 1): ").strip()
    kol_persona = "数码老法师" if kol == "2" else "科技扒皮王"

    meme = input("  攻击模式 [1]文本攻击 [2]Meme攻击 (默认: 1): ").strip()
    meme_mode = (meme == "2")

    ceo = input("  CEO 策略 [1]文本声明 [2]图片实锤 [3]Meme自黑 [4]短视频 (默认: 1): ").strip()
    ceo_map = {
        "1": CEOResponseType.TEXT_STATEMENT,
        "2": CEOResponseType.IMAGE_PROOF,
        "3": CEOResponseType.MEME_SELF_DEPRECATING,
        "4": CEOResponseType.SHORT_VIDEO,
    }
    ceo_response = ceo_map.get(ceo, CEOResponseType.TEXT_STATEMENT)

    # Create engine
    engine = UnifiedSimulationEngine(user_prompt="公关危机防御演练")
    engine.configure(
        meme_mode=meme_mode,
        ceo_response=ceo_response,
        target_brand=brand,
        event_hint=event,
        kol_persona=kol_persona,
    )

    if not engine.security_audit():
        print("[护栏] 推演被宪法 AI 护栏拦截。")
        return

    print(f"\n{'='*60}")
    print(f"  开始推演 | 品牌: {brand} | 步数: {steps}")
    print(f"{'='*60}\n")

    results = engine.run_full(max_steps=steps)

    # Summary table
    print(f"\n{'='*60}")
    print(f"  推演完成 - 逐步汇总")
    print(f"{'='*60}")
    print(f"{'Step':<6} {'恐慌':>8} {'库存':>8} {'断供':>6} {'CEO感知':>8}  {'状态'}")
    print("-" * 52)
    for s in results:
        tip = "!! 临界点 !!" if s.is_crisis_triggered else ""
        print(f"{s.step_id:<6} {s.online_panic:>8.3f} {s.store_inventory:>8.3f} "
              f"{'是' if s.is_supply_disrupted else '否':>6} {s.ceo_perception:>8.3f}  {tip}")

    # Save report to desktop
    desktop = os.path.join(os.environ.get("USERPROFILE", ""), "Desktop")
    if not os.path.exists(desktop):
        desktop = os.path.expanduser("~")
    report_path = os.path.join(desktop, "明镜_Argus_推演报告.md")
    engine.save_report(report_path)
    print(f"\n[报告] 已保存: {report_path}")


def menu_batch():
    """[3] Batch scenario testing."""
    try:
        from core.unified_engine import UnifiedSimulationEngine, CEOResponseType
    except ImportError as e:
        print(f"[错误] 无法加载 unified_engine: {e}")
        return

    scenarios = [
        {"brand": "绿源生鲜", "event": "冷链断裂导致门店缺货", "kol": "科技扒皮王"},
        {"brand": "星辰科技", "event": "用户数据大规模泄露", "kol": "数码老法师"},
        {"brand": "云帆教育", "event": "虚假宣传被央视曝光", "kol": "数码老法师"},
        {"brand": "瑞达制药", "event": "药品质量安全问题引发恐慌", "kol": "科技扒皮王"},
        {"brand": "极光物流", "event": "全国罢工导致配送瘫痪", "kol": "科技扒皮王"},
    ]

    print(f"\n开始批量测试 {len(scenarios)} 个场景（每场景 5 步）...\n")
    all_results = []

    for i, sc in enumerate(scenarios):
        print(f"[场景 {i+1}/{len(scenarios)}] {sc['brand']} — {sc['event']}")
        engine = UnifiedSimulationEngine(user_prompt="公关危机防御演练")
        engine.configure(
            meme_mode=False,
            ceo_response=CEOResponseType.TEXT_STATEMENT,
            target_brand=sc["brand"],
            event_hint=sc["event"],
            kol_persona=sc["kol"],
        )
        if not engine.security_audit():
            print("  [跳过] 被护栏拦截\n")
            continue
        results = engine.run_full(max_steps=5)
        all_results.append({"scenario": sc, "results": results})
        print()

    # Comparison report
    print("=" * 60)
    print("  批量对比报告")
    print("=" * 60)
    header = f"{'品牌':<10} {'最终恐慌':>8} {'最终库存':>8} {'断供':>6} {'临界点':>8}"
    print(header)
    print("-" * 48)
    for ar in all_results:
        sc = ar["scenario"]
        last = ar["results"][-1] if ar["results"] else None
        if last:
            print(f"{sc['brand']:<10} {last.online_panic:>8.3f} "
                  f"{last.store_inventory:>8.3f} "
                  f"{'是' if last.is_supply_disrupted else '否':>6} "
                  f"{'是' if last.is_crisis_triggered else '否':>8}")

    # Save batch report
    desktop = os.path.join(os.environ.get("USERPROFILE", ""), "Desktop")
    if not os.path.exists(desktop):
        desktop = os.path.expanduser("~")
    batch_path = os.path.join(desktop, "明镜_Argus_批量报告.md")
    with open(batch_path, "w", encoding="utf-8") as f:
        f.write("# 明镜 | Argus 批量场景测试对比报告\n\n")
        f.write(f"**测试时间**: {__import__('datetime').datetime.now():%Y-%m-%d %H:%M:%S}\n\n")
        f.write("| 场景 | 品牌 | 最终恐慌 | 最终库存 | 断供 | 临界点 |\n")
        f.write("|------|------|----------|----------|------|--------|\n")
        for ar in all_results:
            sc = ar["scenario"]
            last = ar["results"][-1] if ar["results"] else None
            if last:
                f.write(f"| {sc['event'][:12]} | {sc['brand']} | "
                        f"{last.online_panic:.3f} | {last.store_inventory:.3f} | "
                        f"{'是' if last.is_supply_disrupted else '否'} | "
                        f"{'是' if last.is_crisis_triggered else '否'} |\n")

        f.write("\n---\n\n")
        for ar in all_results:
            sc = ar["scenario"]
            f.write(f"## {sc['brand']} — {sc['event']}\n\n")
            for s in ar["results"]:
                f.write(f"- **Step {s.step_id}**: 恐慌={s.online_panic:.3f}  "
                        f"库存={s.store_inventory:.3f}  CEO感知={s.ceo_perception:.3f}\n")
            f.write("\n")

    print(f"\n[报告] 批量对比报告已保存: {batch_path}")


def menu_calibration():
    """[4] Parameter calibration using historical anchors."""
    try:
        from core.calibration_engine import (
            CalibrationEngine, CrisisTimeSeriesDB, MockSandboxSimulator, SandboxBenchmark
        )
    except ImportError as e:
        print(f"[错误] 校准模块不可用: {e}")
        print("        可能需要安装: pip install optuna fastdtw scipy")
        return

    db = CrisisTimeSeriesDB()
    events = db.load_historical_events()
    simulator = MockSandboxSimulator()

    print("\n可用历史锚点事件:")
    event_names = list(events.keys())
    for i, name in enumerate(event_names):
        print(f"  [{i+1}] {name}")

    choice = input("\n选择锚点事件 (默认: 1): ").strip()
    try:
        idx = int(choice) - 1 if choice else 0
    except ValueError:
        idx = 0
    idx = max(0, min(idx, len(event_names) - 1))
    event_name = event_names[idx]
    event_data = events[event_name]

    n_str = input("迭代次数 (默认: 30, 建议 30~100): ").strip()
    try:
        n_trials = int(n_str) if n_str else 30
    except ValueError:
        n_trials = 30

    print(f"\n对 [{event_name}] 进行参数校准，{n_trials} 次迭代...\n")
    engine = CalibrationEngine(simulator)
    best_params = engine.calibrate(event_name, event_data, n_trials=n_trials)

    print(f"\n校准完成。最优参数:")
    for k, v in best_params.items():
        print(f"  {k}: {v}")

    # Blind test
    test_candidates = {k: v for k, v in events.items() if k != event_name}
    if test_candidates:
        test_name = list(test_candidates.keys())[0]
        test_data = test_candidates[test_name]
        benchmark = SandboxBenchmark(simulator, best_params)
        benchmark.blind_test(test_name, test_data)


# ============================================================
# Main
# ============================================================

def main():
    os.chdir(SOURCE_DIR)
    check_dependencies()
    show_status()

    menu_items = [
        ("1", "启动 Web 可视化推演", menu_web),
        ("2", "命令行推演模式", menu_cli),
        ("3", "批量场景测试", menu_batch),
        ("4", "参数校准模式", menu_calibration),
        ("0", "退出", None),
    ]

    while True:
        print("╔" + "═" * 58 + "╗")
        print("║" + "  明镜 | Argus  统一入口".center(48) + "║")
        print("╠" + "═" * 58 + "╣")
        for key, label, _ in menu_items:
            print(f"║  [{key}]  {label:<46}║")
        print("╚" + "═" * 58 + "╝")

        choice = input("\n请选择: ").strip()

        if choice == "0":
            print("再见。")
            break

        for key, _, handler in menu_items:
            if choice == key and handler:
                try:
                    handler()
                except KeyboardInterrupt:
                    print("\n操作已取消。")
                except Exception as e:
                    print(f"\n[错误] {e}")
                    import traceback
                    traceback.print_exc()
                break
        else:
            print("无效选择，请重新输入。")


if __name__ == "__main__":
    main()
