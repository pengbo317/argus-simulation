# Argus — AI-Powered Sociological Prediction Simulation System

<p align="center">
  <img src="logo.jpg" alt="Argus Logo" width="200" />
</p>

<p align="center">
  <em>Argus 之名源于希腊神话中的百眼巨人，象征全方位的洞察力与预见能力。系统Logo采用"多眼之鸟对镜自照"的视觉意象，寓意深度洞察、自我反思与智慧。</em>
</p>

<p align="center">
  <a href="https://opensource.org/licenses/MIT"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT" /></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.8+-blue.svg" alt="Python 3.8+" /></a>
  <a href="https://github.com/pengbo317/argus-simulation/stargazers"><img src="https://img.shields.io/github/stars/pengbo317/argus-simulation?style=social" alt="GitHub Stars" /></a>
  <a href="https://github.com/pengbo317/argus-simulation"><img src="https://img.shields.io/github/last-commit/pengbo317/argus-simulation" alt="Last Commit" /></a>
</p>

---

## What is Argus?

Argus 是一个基于大语言模型的社会学预测模拟系统。通过**多角色对话推演**，模拟复杂社会事件的发展轨迹和舆论演变过程。

不同于传统的静态舆情分析工具，Argus **动态推演**各方角色（政府、企业、媒体、公众、KOL等）的互动，预测事件的传播路径和风险点，为决策者提供数据驱动的预判能力。

### Design Philosophy — 四层耦合推演架构

```
层面 1 社会层：KOL煽动 → 迷因传播感染200+虚拟主体
      │ panic ×1.2 → 线下冲击
      ▼
层面 2a 物理层：库存 -= 冲击×0.3
      │               │
      │               ▼
      │ 层面 2b 供应链层：库存<0.25 → 供应链中断
      │
      ▼ real_pressure ×0.35 → CEO感知
层面 3 组织层：OrgFunnel衰减 → CEO系统性失明
      │
      ▼
层面 4 影子层：MasterScheduler独立临界点验证
```

---

## Key Features

| 特性 | 描述 |
|------|------|
| **多角色对话推演** | 模拟政府、企业公关、媒体记者、普通网民、意见领袖等角色互动 |
| **CEO 决策模式** | 在推演关键节点暂停，允许用户介入做出决策，影响事件走向 |
| **法律风险审查** | 自动识别推演内容中涉及的法律合规风险点 |
| **舆情校准引擎** | 基于真实舆情数据校准推演结果参数 |
| **批量推演** | 支持大规模并行场景测试（8大行业 × 50+场景） |
| **推演回放** | 完整记录推演过程，支持复盘分析和数据导出 |
| **零依赖降级** | 无 LLM API 时自动降级为内置模板模式，所有功能正常运行 |

---

## Quick Start

### Prerequisites

- Python 3.8+
- LLM API 访问权限（可选，用于启用 AI 对话生成）

### Installation

```bash
# 1. 克隆仓库
git clone https://github.com/pengbo317/argus-simulation.git
cd argus-simulation

# 2. 安装依赖
pip install -r requirements.txt

# 3. （可选）配置 LLM API
# 编辑 interactive_server.py，设置 API Key
# 或设置环境变量：OPENAI_API_KEY=sk-xxx

# 4. 启动服务器
python run.py
```

### Access

启动后打开浏览器访问：

| 界面 | 地址 | 用途 |
|------|------|------|
| 推演可视化 | `http://localhost:5000/` | 实时查看推演过程、4层指标面板 |
| CEO决策工作台 | `http://localhost:5000/simulation_ceo` | 交互式决策、多路径并行推演 |
| CLI批量推演 | `python cli_batch.py` | 命令行批量场景测试 |

---

## Architecture

```
                     ┌─────────────┐
                     │   run.py    │  统一入口 (4项交互菜单)
                     └──────┬──────┘
                            │
            ┌───────────────┼────────────────┐
            ▼               ▼                ▼
     ┌──────────────┐ ┌──────────┐  ┌───────────────────┐
     │ CLI Mode     │ │ Web Mode │  │ Interactive Server │
     └──────┬───────┘ └────┬─────┘  └─────────┬─────────┘
            │              │                  │
            └──────────────┼──────────────────┘
                           ▼
               ┌──────────────────────┐
               │ UnifiedSimulationEngine  │
               │  · LLM KOL Engine        │
               │  · Meme Contagion        │
               │  · Cross-Layer Graph     │
               │  · OrgFunnel             │
               │  · MasterScheduler       │
               └───────────────────────┘
```

---

## Project Structure

```
Argus/
├── run.py                       # 统一入口 (交互菜单)
├── interactive_server.py        # Flask REST API (30+ 端点)
├── cli_batch.py                 # CLI 批量推演 (8行业 × 50场景)
├── logo.jpg                     # 系统Logo
├── core/
│   ├── unified_engine.py        # ★ 核心引擎：推演循环 + LLM API + 报告
│   ├── meme_engine.py           # 迷因传播数学模型
│   ├── guardrail_honeypot.py    # 安全沙箱
│   ├── master_scheduler.py      # 跨层调度器
│   ├── calibration_engine.py    # 参数校准引擎
│   ├── interactive_engine.py    # 交互式推演引擎
│   ├── personas.py              # 200+ 虚拟主体人设
│   ├── scenarios.py             # ~50 场景模板
│   └── legal_reference.py       # 法律合规参考库
├── web/
│   ├── simulation.html          # 推演可视化前端
│   └── simulation_ceo.html      # CEO 交互决策工作台
└── docs/                        # 文档
```

---

## CLI Batch Tool

```bash
# 交互模式
python cli_batch.py

# 命令行指定行业
python cli_batch.py --industry food --brands 3 --steps 10

# 全部行业批量测试
python cli_batch.py --all-industries --brands 5

# 列出可用场景
python cli_batch.py --list-scenarios
```

**支持行业**: food · tech · auto · health · finance · realestate · education · retail

---

## Key APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/init` | 初始化推演（品牌/角色/模态配置） |
| POST | `/api/step_all` | 并行推进所有路径 |
| POST | `/api/decide_all` | 在所有暂停路径注入CEO决策 |
| POST | `/api/report` | 生成 Markdown 推演报告 |
| GET | `/api/state_all` | 获取所有路径聚合状态 |
| POST | `/api/export/excel` | 导出 Excel 数据 |
| POST | `/api/export/pdf` | 导出 PDF 报告 |
| POST | `/api/replay/save` | 保存回放快照 |

完整 API 文档见：[API Reference](docs/API.md)

---

## Documentation

| 文档 | 语言 | 说明 |
|------|------|------|
| [使用说明书](docs/使用说明书_开源.md) | 中文 | 完整用户手册 |
| [User Manual](docs/User-Manual_Open.md) | English | Full user guide |

---

## Use Cases

- 🏢 **企业危机管理**：模拟产品召回、品牌危机等场景的舆论演变
- 🏛️ **公共政策模拟**：预测政策发布后的社会反应和传播路径
- 🎓 **学术研究**：社会学、传播学研究的数据生成和假设验证
- 📊 **舆情分析**：为公关策略提供数据驱动的预判
- 🔒 **红队演练**：压力测试企业的危机响应能力

---

## Contributing

欢迎贡献代码、文档和场景模板！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/amazing`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing`)
5. 创建 Pull Request

---

## Commercial Use

如需商用授权、定制开发或技术支持：

| 渠道 | 联系方式 |
|------|----------|
| 💬 微信 | **pengbo317** |
| 📧 邮箱 | pengbo317@example.com |
| 🌐 官网 | https://www.argus-sim.com |

> 个人开发者提供轻量级商用方案：SaaS订阅、私有化部署、培训工作坊。

---

## License

本项目采用 [MIT License](LICENSE) 开源协议。您可以自由使用、修改和分发。

Copyright © 2026 Argus Simulation Project. All rights reserved under MIT.