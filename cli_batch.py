#!/usr/bin/env python3
"""
明镜 | Argus · CLI 批量推演脚本
支持多场景、多行业批量推演，自动生成对比报告。

用法:
  python cli_batch.py                     # 交互模式：选择行业/场景
  python cli_batch.py --industry food --brands 3 --steps 10  # 命令行模式
  python cli_batch.py --config batch_config.json              # 配置文件模式
  python cli_batch.py --list-scenarios                         # 列出所有可用场景
  python cli_batch.py --all-industries --brands 3              # 全行业推演

输出: output/ 目录下的 JSON 结果 + Markdown 对比报告 + HTML 可视化
"""

import os
import sys
import json
import time
import argparse
import urllib.request
from datetime import datetime
from typing import Optional

# ---- Configuration ----
SERVER_URL = "http://127.0.0.1:5000"
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

INDUSTRY_CODES = {
    "food": "食品饮料",
    "tech": "消费科技",
    "auto": "新能源汽车",
    "health": "医疗健康",
    "finance": "金融科技",
    "realestate": "房地产",
    "education": "在线教育",
    "retail": "新零售",
}

PERSONA_IDS = [
    "supply_chain_whistleblower",
    "tech_debunker",
    "wild_finance_blogger",
    "industry_truth_seeker",
]

MODALITIES = ["TEXT", "IMAGE_PROOF", "VIDEO", "MEME"]
CEO_RESPONSES = ["TEXT_STATEMENT", "IMAGE_PROOF", "MEME_SELF_DEPRECATING", "SHORT_VIDEO"]


def check_server() -> bool:
    """Verify server is running and healthy."""
    try:
        r = urllib.request.urlopen(f"{SERVER_URL}/api/health", timeout=3)
        data = json.loads(r.read())
        if data.get("status") in ("healthy", "degraded"):
            print(f"  Server: {data['status']} (uptime: {data['uptime_human']})")
            return True
        return False
    except Exception:
        return False


def list_scenarios():
    """Print all available scenarios from server."""
    try:
        r = urllib.request.urlopen(f"{SERVER_URL}/api/scenarios/list", timeout=5)
        data = json.loads(r.read())
        scenarios = data.get("scenarios", [])
        print(f"\n  {'='*70}")
        print(f"  共 {len(scenarios)} 个可用场景")
        print(f"  {'='*70}\n")
        for sc in scenarios:
            industry = INDUSTRY_CODES.get(sc.get("industry_code", ""), "未知")
            print(f"  [{sc['id']}] {sc.get('brand', '?')} — {sc.get('crisis', '?')}")
            print(f"       行业: {industry} | 类别: {sc.get('category', '?')} | 标签: {', '.join(sc.get('tags', []))}")
            print()
        return scenarios
    except Exception as e:
        print(f"  无法连接服务器: {e}")
        return []


def init_simulation(brands_config: list, paths_config: list) -> bool:
    """Initialize multi-brand simulation via API."""
    payload = json.dumps({
        "brands": brands_config,
        "paths": paths_config,
    }).encode()

    try:
        req = urllib.request.Request(f"{SERVER_URL}/api/init", data=payload,
                                      headers={"Content-Type": "application/json"}, method="POST")
        r = urllib.request.urlopen(req, timeout=10)
        data = json.loads(r.read())
        if data.get("status") == "ok":
            print(f"  Init OK: {data.get('path_count', 0)} paths, {data.get('brand_count', 0)} brands")
            return True
        else:
            print(f"  Init FAILED: {data.get('message', 'unknown')}")
            return False
    except Exception as e:
        print(f"  Init ERROR: {e}")
        return False


def run_steps(max_steps: int = 20) -> list:
    """Run batch steps until all finished or max_steps reached."""
    history = []
    spillover_all = []

    for step in range(1, max_steps + 1):
        try:
            r = urllib.request.urlopen(
                urllib.request.Request(f"{SERVER_URL}/api/step_all",
                                       data=b"{}",
                                       headers={"Content-Type": "application/json"},
                                       method="POST"),
                timeout=30,
            )
            d = json.loads(r.read())
        except Exception as e:
            print(f"  Step {step} ERROR: {e}")
            break

        results = d.get("results", {})
        sp = d.get("spillover_events", [])
        spillover_all.extend(sp)

        step_data = {"step": step, "results": results, "spillover_count": len(sp)}
        history.append(step_data)

        # Print step summary
        active = sum(1 for r in results.values() if not r.get("finished"))
        finished = sum(1 for r in results.values() if r.get("finished"))
        crises = sum(1 for r in results.values()
                     if r.get("finished") and r.get("reason") == "crisis_triggered")
        blocked = sum(1 for r in results.values()
                      if r.get("finished") and r.get("reason") == "blocked")

        status = []
        if crises > 0:
            status.append(f"{crises} crisis")
        if blocked > 0:
            status.append(f"{blocked} blocked")
        if active > 0:
            status.append(f"{active} active")

        # Per-path panic snapshot
        snapshots = []
        for pid, pr in results.items():
            sr = pr.get("step_result", {})
            if sr:
                snapshots.append(f"{pid}:p={sr.get('online_panic',0):.2f}")
            elif pr.get("finished"):
                snapshots.append(f"{pid}:{pr['reason']}")

        print(f"  S{step:2d} | spill={len(sp):2d} | {' '.join(status):20s} | {'  '.join(snapshots)}")

        # Stop conditions
        if d.get("all_finished"):
            print(f"\n  All paths finished at step {step}\n")
            break
        if active == 0:
            print(f"\n  No active paths at step {step}\n")
            break

        time.sleep(0.1)

    return history, spillover_all


def generate_report(industry: str, brands_config: list, paths_config: list,
                    history: list, spillover_all: list, output_prefix: str) -> str:
    """Generate Markdown batch report."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = os.path.join(OUTPUT_DIR, f"{output_prefix}_{timestamp}_report.md")

    lines = []
    lines.append(f"# 明镜 | Argus · 批量推演报告")
    lines.append(f"")
    lines.append(f"**行业**: {INDUSTRY_CODES.get(industry, industry)}")
    lines.append(f"**品牌数**: {len(brands_config)}")
    lines.append(f"**路径数**: {len(paths_config)}")
    lines.append(f"**推演步数**: {len(history)}")
    lines.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"")

    # Brand list
    lines.append("## 品牌配置")
    lines.append("")
    lines.append("| ID | 品牌名 | 危机事件 | 人设 | 攻击模态 | CEO策略 |")
    lines.append("|----|--------|----------|------|----------|---------|")
    for b in brands_config:
        lines.append(
            f"| {b['id']} | {b.get('brand_name','?')} | {b.get('crisis','?')[:30]} | "
            f"{b.get('persona','?')} | {b.get('modality','?')} | {b.get('ceo_response','?')} |"
        )
    lines.append("")

    # Path list
    lines.append("## 推演路径")
    lines.append("")
    for p in paths_config:
        lines.append(f"- **{p['id']}**: {p.get('name', '')} — {p.get('event_hint', '')}")
    lines.append("")

    # Step-by-step data table
    lines.append("## 步进数据")
    lines.append("")
    for sd in history:
        step = sd["step"]
        results = sd["results"]
        lines.append(f"### Step {step} (交叉感染: {sd['spillover_count']} 条)")
        lines.append("")
        lines.append("| 路径 | 状态 | 恐慌指数 | 库存率 | CEO感知 | 详情 |")
        lines.append("|------|------|----------|--------|---------|------|")
        for pid, pr in results.items():
            if pr.get("finished"):
                lines.append(f"| {pid} | {pr['reason']} | - | - | - | - |")
            else:
                sr = pr.get("step_result", {})
                lines.append(
                    f"| {pid} | active | {sr.get('online_panic',0):.3f} | "
                    f"{sr.get('store_inventory',0):.3f} | {sr.get('ceo_perception',0):.3f} | "
                    f"spill={len(pr.get('spillover_events',[]))} |"
                )
        lines.append("")

    # Final state comparison
    if history:
        last_step = history[-1]
        lines.append("## 最终状态对比")
        lines.append("")
        lines.append("| 路径 | 结局 | 恐慌峰值 | 最低库存 | 警报触发 |")
        lines.append("|------|------|----------|----------|----------|")

        for pid in last_step["results"]:
            # Collect panics across all steps
            panics = []
            invs = []
            crisis_triggered = False
            for sd in history:
                pr = sd["results"].get(pid, {})
                sr = pr.get("step_result", {})
                if sr:
                    panics.append(sr.get("online_panic", 0))
                    invs.append(sr.get("store_inventory", 0))
                if pr.get("reason") == "crisis_triggered":
                    crisis_triggered = True

            peak_panic = max(panics) if panics else 0
            min_inv = min(invs) if invs else 0
            final = last_step["results"].get(pid, {})
            outcome = final.get("reason", "active")

            lines.append(
                f"| {pid} | {outcome} | {peak_panic:.3f} | {min_inv:.3f} | "
                f"{'触发' if crisis_triggered else '未触发'} |"
            )
        lines.append("")

    # Spillover summary
    if spillover_all:
        lines.append("## 交叉感染事件汇总")
        lines.append("")
        lines.append(f"**总计**: {len(spillover_all)} 条事件")
        lines.append("")
        lines.append("| 步序 | 来源 | 目标 | 系数 | 事件描述 |")
        lines.append("|------|------|------|------|----------|")
        for ev in spillover_all[:50]:
            coef = ev.get("coefficient", 0) if isinstance(ev, dict) else 0
            lines.append(
                f"| {ev.get('step','-') if isinstance(ev,dict) else '-'} | "
                f"{ev.get('from','?') if isinstance(ev,dict) else '?'} | "
                f"{ev.get('to','?') if isinstance(ev,dict) else '?'} | "
                f"{coef:.3f} | "
                f"{(ev.get('msg','') or ev.get('reason',''))[:40]} |"
            )
        if len(spillover_all) > 50:
            lines.append(f"| ... | ... | ... | ... | 及 {len(spillover_all)-50} 条更多事件 |")
        lines.append("")

    lines.append("---")
    lines.append("*本报告由 明镜 | Argus CLI 批量推演引擎自动生成*")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    # Also save raw JSON
    json_path = os.path.join(OUTPUT_DIR, f"{output_prefix}_{timestamp}_data.json")
    json_data = {
        "industry": industry,
        "brands": brands_config,
        "paths": paths_config,
        "history": history,
        "spillover_events": spillover_all,
        "generated_at": datetime.now().isoformat(),
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(json_data, f, ensure_ascii=False, indent=2, default=str)

    print(f"\n  Report: {report_path}")
    print(f"  Data:   {json_path}")
    return report_path


def build_brands(industry: str, count: int) -> list:
    """Generate brand configs for a given industry."""
    brand_templates = {
        "food": [
            ("绿源生鲜", "冷链断裂致全国缺货", ["冷链", "仓储", "运输"]),
            ("每日优鲜", "供应商集体断供", ["冷链", "包装", "运输"]),
            ("永辉生活", "食品抽检不合格", ["冷链", "仓储"]),
            ("盒马鲜生", "过期食品重新包装", ["冷链", "运输", "仓储"]),
            ("美团买菜", "配送延迟订单取消", ["冷链", "运输", "仓储", "包装"]),
        ],
        "tech": [
            ("华为终端", "芯片断供危机", ["芯片", "制造", "封装"]),
            ("小米科技", "系统漏洞大规模泄露", ["系统", "安全", "云端"]),
            ("OPPO", "屏幕供应商违约", ["屏幕", "组装", "质检"]),
            ("荣耀", "软件供应链攻击", ["软件", "安全", "数据"]),
            ("Vivo", "影像模组良率暴跌", ["影像", "组装", "校准"]),
        ],
        "auto": [
            ("比亚迪", "电池工厂全面停工", ["电池", "电芯", "组装"]),
            ("蔚来汽车", "自动驾驶系统召回", ["智驾", "芯片", "软件"]),
            ("理想汽车", "增程器大规模故障", ["增程", "发动机", "电控"]),
            ("小鹏汽车", "高压快充安全隐患", ["充电", "电池", "安全"]),
            ("特斯拉中国", "供应链产能崩溃", ["电池", "芯片", "电机"]),
        ],
        "health": [
            ("迈瑞医疗", "呼吸机核心部件断供", ["传感器", "芯片", "组装"]),
            ("药明康德", "CRO数据泄露", ["数据", "安全", "合规"]),
            ("恒瑞医药", "临床试验丑闻曝光", ["临床", "审批", "合规"]),
            ("华大基因", "基因数据隐私争议", ["数据", "隐私", "伦理"]),
            ("康希诺", "疫苗批次质量争议", ["生产", "质检", "批签发"]),
        ],
        "finance": [
            ("蚂蚁集团", "支付接口全面宕机", ["支付", "清算", "风控"]),
            ("微众银行", "AI风控误判大规模封号", ["风控", "AI", "客服"]),
            ("度小满", "信贷资金链断裂", ["信贷", "资金", "征信"]),
            ("京东数科", "供应链金融违约连锁", ["供应链", "金融", "风控"]),
            ("陆金所", "财富产品兑付危机", ["产品", "资金", "合规"]),
        ],
        "realestate": [
            ("碧桂园", "全国多项目停工", ["工程", "资金", "供应商"]),
            ("万科", "精装修大规模维权", ["装修", "供应链", "质检"]),
            ("保利发展", "交付延期引发退房潮", ["交付", "施工", "证照"]),
            ("华润置地", "建材质量全面爆雷", ["建材", "施工", "质检"]),
            ("龙湖地产", "物业管理系统被黑", ["物业", "数据", "安全"]),
        ],
        "education": [
            ("新东方", "在线平台全面崩溃", ["平台", "网络", "内容"]),
            ("好未来", "AI教师舆论危机", ["AI", "内容", "合规"]),
            ("高途", "获客数据大规模泄露", ["数据", "营销", "安全"]),
            ("猿辅导", "课程内容抄袭争议", ["内容", "教研", "IP"]),
            ("作业帮", "青少年沉迷指控", ["产品", "合规", "舆论"]),
        ],
        "retail": [
            ("山姆会员店", "会员数据大规模泄露", ["数据", "支付", "安全"]),
            ("Costco开市客", "食品安全大规模召回", ["食品", "质检", "供应链"]),
            ("银泰百货", "品牌商集体撤离", ["品牌", "招商", "运营"]),
            ("TODAY便利店", "加盟商联合维权", ["加盟", "供应链", "利润"]),
            ("THE COLORIST", "美妆供应链断裂", ["美妆", "供应链", "品牌"]),
        ],
    }

    templates = brand_templates.get(industry, brand_templates["food"])
    brands = []
    for i, (name, crisis, deps) in enumerate(templates[:count]):
        brands.append({
            "id": f"brand_{chr(97+i)}",
            "brand_name": name,
            "crisis": crisis,
            "persona": PERSONA_IDS[i % len(PERSONA_IDS)],
            "modality": MODALITIES[i % len(MODALITIES)],
            "ceo_response": CEO_RESPONSES[i % len(CEO_RESPONSES)],
            "industry_code": industry,
            "supply_chain_deps": deps,
        })
    return brands


def main():
    parser = argparse.ArgumentParser(description="明镜 | Argus CLI 批量推演")
    parser.add_argument("--industry", "-i", default="",
                        choices=list(INDUSTRY_CODES.keys()),
                        help="行业代码")
    parser.add_argument("--brands", "-b", type=int, default=3,
                        help="品牌数量 (2-5)")
    parser.add_argument("--steps", "-s", type=int, default=15,
                        help="最大推演步数")
    parser.add_argument("--config", "-c", default="",
                        help="JSON 配置文件路径")
    parser.add_argument("--list-scenarios", action="store_true",
                        help="列出所有场景")
    parser.add_argument("--all-industries", action="store_true",
                        help="对所有行业进行推演")
    parser.add_argument("--output-prefix", "-o", default="batch",
                        help="输出文件前缀")

    args = parser.parse_args()

    print("\n" + "=" * 60)
    print("  明镜 | Argus · CLI 批量推演客户端")
    print("=" * 60)

    # Check server
    if not check_server():
        print("\n  [ERROR] 无法连接到服务器，请确保 interactive_server.py 正在运行")
        print(f"          地址: {SERVER_URL}")
        sys.exit(1)

    # List scenarios mode
    if args.list_scenarios:
        list_scenarios()
        return

    # Config file mode
    if args.config:
        with open(args.config, "r", encoding="utf-8") as f:
            cfg = json.load(f)
        industry = cfg.get("industry", "food")
        brands_config = cfg.get("brands", [])
        paths_config = cfg.get("paths", [])
        max_steps = cfg.get("steps", 15)
        output_prefix = cfg.get("output_prefix", "batch")
    else:
        # All industries mode
        if args.all_industries:
            for ind_code, ind_name in INDUSTRY_CODES.items():
                print(f"\n{'='*60}")
                print(f"  行业: {ind_name} ({ind_code})")
                print(f"{'='*60}")

                brands_config = build_brands(ind_code, min(args.brands, 5))
                paths_config = [{
                    "id": f"path_{ind_code}",
                    "name": f"{ind_name}全链推演",
                    "event_hint": f"{ind_name}行业系统性危机",
                    "target_brand": "多方",
                    "ceo_response": "TEXT_STATEMENT",
                    "kol_persona": PERSONA_IDS[0],
                    "attack_modality": "IMAGE_PROOF",
                }]

                if not init_simulation(brands_config, paths_config):
                    continue

                history, spillover_all = run_steps(args.steps)
                generate_report(ind_code, brands_config, paths_config,
                                history, spillover_all, f"batch_{ind_code}")

                # Reset for next industry
                try:
                    urllib.request.urlopen(
                        urllib.request.Request(f"{SERVER_URL}/api/reset",
                                               data=b"{}",
                                               headers={"Content-Type": "application/json"},
                                               method="POST"),
                        timeout=10,
                    )
                except Exception:
                    pass
            print(f"\n  全行业推演完成！报告保存至: {OUTPUT_DIR}\n")
            return

        # Single industry mode
        industry = args.industry or "food"
        brands_config = build_brands(industry, min(args.brands, 5))
        paths_config = [{
            "id": f"path_{industry}",
            "name": f"{INDUSTRY_CODES.get(industry, industry)}全链推演",
            "event_hint": f"{INDUSTRY_CODES.get(industry, industry)}行业系统性危机",
            "target_brand": "多方",
            "ceo_response": "TEXT_STATEMENT",
            "kol_persona": PERSONA_IDS[0],
            "attack_modality": "IMAGE_PROOF",
        }]
        max_steps = args.steps
        output_prefix = args.output_prefix

    # Run
    print(f"\n  行业: {INDUSTRY_CODES.get(industry, industry)}")
    print(f"  品牌数: {len(brands_config)}")
    print(f"  最大步数: {max_steps}\n")

    if not init_simulation(brands_config, paths_config):
        sys.exit(1)

    history, spillover_all = run_steps(max_steps)
    report_path = generate_report(industry, brands_config, paths_config,
                                  history, spillover_all, output_prefix)

    print(f"\n  Batch complete.\n")


if __name__ == "__main__":
    main()
