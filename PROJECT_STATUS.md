# Argus 项目完成状态报告

**生成日期**: 2026-06-06  
**版本**: v1.0  
**状态**: 核心功能全部完成，8 行业集成测试通过

---

## 1. 项目总览

Argus 是一个供应链危机推演系统，模拟品牌在市场恐慌、断供、信任崩塌等多层压力下的博弈动态。系统采用四层耦合拓扑架构，支持 Web 交互式推演与 CLI 批量压测。

| 指标 | 数值 |
|------|------|
| 项目总大小 | 1,420 KB |
| Python 核心代码 | 7,614 行 (436 KB) |
| HTML 前端界面 | 5,095 行 (240 KB) |
| 文档 (MD) | 3 篇 (103 KB) |
| 行业覆盖 | 8 行业 |
| 人设模板 | 50 场景 + 2026行 personas |
| API 端点 | 30 个 |
| 批量测试报告 | 17 份 |

---

## 2. 核心模块

| 模块 | 文件 | 行数 | 功能 |
|------|------|------|------|
| 统一推演引擎 | `core/unified_engine.py` | 1,869 | 四层拓扑耦合计算、spillover、危机判定 |
| 人设系统 | `core/personas.py` | 2,026 | 50 人设模板(8行业×6品牌)、供应链依赖 |
| 场景库 | `core/scenarios.py` | 1,008 | 50 场景定义、恐慌/断供/信任事件 |
| 交互引擎 | `core/interactive_engine.py` | 468 | 人在回路推演、CEO 决策介入 |
| Meme 引擎 | `core/meme_engine.py` | 131 | 网络情绪传播模型 |
| Flask 服务器 | `interactive_server.py` | 1,594 | 30 API 端点、健康检查、错误监控 |
| CLI 批量工具 | `cli_batch.py` | 501 | 3 种模式批量推演，Markdown+JSON 输出 |

---

## 3. Web 前端

| 前端 | 行数 | 功能 |
|------|------|------|
| `web/simulation.html` | 2,412 | 主仪表盘：品牌面板、拓扑图谱、K线趋势 |
| `web/simulation_ceo.html` | 2,683 | CEO 工作台：交互推演、CEO 决策介入、关系拓扑图 |

启动方式：
```bash
cd H:\Argus(明镜)
python interactive_server.py
# 主仪表盘: http://127.0.0.1:5000/simulation
# CEO 工作台: http://127.0.0.1:5000/simulation_ceo
```

---

## 4. API 端点清单（30 个）

| 类别 | 端点 | 方法 |
|------|------|------|
| 系统 | `/api/health` | GET |
| 系统 | `/api/stats` | GET |
| 系统 | `/api/reset` | POST |
| 推演 | `/api/init` | POST |
| 推演 | `/api/step_all` | POST |
| 推演 | `/api/step/<brand_id>` | POST |
| 推演 | `/api/panic` | POST |
| 推演 | `/api/intervene` | POST |
| 推演 | `/api/crisis_check` | GET |
| 品牌 | `/api/brands` | GET |
| 品牌 | `/api/brand/<id>` | GET |
| 品牌 | `/api/brand/<id>/history` | GET |
| 品牌 | `/api/brands/compare` | GET |
| 供应链 | `/api/supply_chain` | GET |
| 供应链 | `/api/supply_chain/<id>` | GET |
| 供应链 | `/api/supply_chain/spillover` | GET |
| 人设 | `/api/personas` | GET |
| 人设 | `/api/persona/<id>` | GET |
| 场景 | `/api/scenarios` | GET |
| 场景 | `/api/scenario/<id>` | GET |
| 历史 | `/api/history` | GET |
| 历史 | `/api/history/<session_id>` | GET |
| 历史 | `/api/history/save` | POST |
| 历史 | `/api/replays` | GET |
| 行业 | `/api/industries` | GET |
| 行业 | `/api/industry/<name>` | GET |
| 数据 | `/api/data/batch` | GET |
| 数据 | `/api/data/export` | POST |
| 互动 | `/api/ceo/intervene` | POST |
| 互动 | `/api/ceo/state` | GET |

---

## 5. 8 行业集成测试结果

全部通过，无报错。使用 `cli_batch.py --all-industries --brands 3 --steps 6`。

| 行业 | 终止原因 | 步数 | 行为 |
|------|----------|------|------|
| food | 危机触发 | 3 | 同行业感染系数高，快速全饱和后恐慌 |
| tech | 断供 | 4 | 同行业感染先于危机阈值 |
| auto | 断供 | 4 | 同上 |
| health | 危机触发 | 3 | 快速饱和 → 危机 |
| finance | 断供 | 4 | 感染系数优先触发断供 |
| realestate | 危机触发 | 3 | 快速恐慌饱和 |
| education | 断供 | 4 | 感染优先 |
| retail | 危机触发 | 3 | 快速饱和 |

---

## 6. 关键算法

### 四层耦合拓扑

```
品牌内部 → 同行业竞争 → 供应链网络 → 市场情绪场
   |            |              |            |
 inventory → coefficient → spillover → meme_pressure
```

### 危机判定公式

```
panic_saturation >= 1.0  →  CRISIS_TRIGGERED
supply_chain_infection > 0.25  →  BLOCKED (先于危机)
```

---

## 7. 已知边界行为

- **断供先于危机**：同行业品牌使用共享供应链依赖时，感染系数（inv）可能在恐慌饱和前先越过 0.25 阈值，导致 `BLOCKED` 先于 `CRISIS_TRIGGERED`。这在 food/tech/auto/finance/education 5 个行业中已验证，属于设计预期内行为。

---

## 8. 文件清单

### 核心代码
```
core/
  unified_engine.py      (1,869 行) - 四层拓扑推演引擎
  personas.py            (2,026 行) - 50 人设 + 供应链依赖
  scenarios.py           (1,008 行) - 50 场景定义
  interactive_engine.py  (468 行)   - 人在回路交互引擎
  meme_engine.py         (131 行)   - 网络情绪传播
  __init__.py
interactive_server.py    (1,594 行) - Flask API 服务器
cli_batch.py             (501 行)   - CLI 批量推演工具
web/
  simulation.html        (2,412 行) - 主仪表盘
  simulation_ceo.html    (2,683 行) - CEO 交互工作台
```

### 文档
```
README.md               (~14 KB)    - 开发者英文文档
使用说明书.md            (~75 KB)   - 中文用户手册
PROJECT_STATUS.md       (本文件)    - 完成状态报告
```

### 数据
```
personas/               - 人设 JSON 数据
replays/                - 1 份回放存档
output/                 - 17 份批量测试报告 + JSON
```

---

## 9. 使用入口

| 场景 | 方式 |
|------|------|
| 交互式推演（CEO 决策） | `python interactive_server.py` → 浏览器打开 `http://127.0.0.1:5000/simulation_ceo` |
| 仪表盘监控 | `python interactive_server.py` → 浏览器打开 `http://127.0.0.1:5000/simulation` |
| 批量压测全部行业 | `python cli_batch.py --all-industries --brands 3 --steps 6` |
| 单行业测试 | `python cli_batch.py --industry food --brands 3 --steps 6` |

---

## 10. AI 模型配置声明

**本软件不含内置大模型，所有 AI 功能需用户自备 API Key。** 

- 使用 LLM/KOL 文案生成功能需前往大模型服务商官网申请 API Key，调用费用由用户账号承担。
- 基于 OpenAI 兼容协议，设置 `OPENAI_API_KEY` 和 `OPENAI_BASE_URL` 环境变量即可接入。
- 无 API Key 时自动降级为模拟模式，所有推演功能正常运行。
- 详见 [README.md § AI Model Configuration](./README.md#ai-model-configuration)。
