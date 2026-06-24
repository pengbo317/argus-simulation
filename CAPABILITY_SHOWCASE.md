# 明镜 | Argus 能力展示

> **供应链危机推演系统 — 面向企业风控的 Multi-Layer Simulation Sandbox**

---

## 一句话定位

**Argus** 在虚拟沙盘中模拟品牌被 KOL 煽动攻击后，恐慌如何从社交网络蔓延到门店库存、供应链断裂、再到 CEO 系统性失明的全过程。支持人在回路交互决策与 8 行业批量压测。

---

## 核心架构

```
  攻击层 (KOL Engine)         防御层 (CEO Response)
        │                            ▲
        ▼                            │
┌───────────────────────────────────────────────┐
│  L1 社交认知层   MemeEngine × 200 Agent       │
│  panic 从 0 → 1.00，4 种模态 (TEXT/IMAGE/     │
│  VIDEO/MEME) 差异化传染                        │
├───────────────────────────────────────────────┤
│  L2a 物理业务层  inventory -= shock × 0.3     │
│  L2b 供应链层    inv < 0.25 → disruption      │
├───────────────────────────────────────────────┤
│  L3 组织权力层   OrgFunnel: 真实压力 × 0.35   │
│  → CEO 感知衰减 → 系统性失明                   │
├───────────────────────────────────────────────┤
│  L4 影子校验层   MasterScheduler 独立临界点    │
│  验证：panic > 0.8 ∧ inv < 0.25 → 危机触发     │
└───────────────────────────────────────────────┘
```

---

## 关键能力

### 1. 多品牌交叉感染

5 品牌同行业并行推演，共享供应链依赖自动产生 spillover 事件（20 条/步），同行业感染系数 0.25，跨行业 0.05。

### 2. CEO 人在回路

CEO 工作台每步暂停，注入 4 种应对策略（文本声明 / 图片实锤 / Meme 自黑 / 短视频），实时评估辟谣有效性与反噬风险。

### 3. 8 行业批量压测

一行命令跑完 8 行业 × 3 品牌 × 6 步推演，自动生成 Markdown 对比报告 + JSON 数据文件。

### 4. 全输出链路

| 格式 | 产出 |
|------|------|
| Markdown | 分步推演报告 + 批量对比报告 |
| Excel | 品牌级指标数据表 (panic/inv/CEO/spillover) |
| PDF | 带图表的正式报告 |
| JSON | 完整推演数据（供二次分析） |
| Replay | 推演回放存档（可恢复继续） |

### 5. 安全护栏

- 宪法 AI 意图审查：拦截 "摧毁""搞垮" 等恶意输入
- 蜜罐毒化监测：检测参数探测行为并记录
- 所有攻击操作限制在沙箱内，无外部系统影响

---

## 技术指标

| 项目 | 数值 |
|------|------|
| 核心代码 | 7,614 行 Python |
| Web 前端 | 5,095 行 HTML/CSS/JS |
| API 端点 | 30 个 (Flask REST) |
| 人设模板 | 50 场景 + 200 Agent 画像 |
| 行业覆盖 | 食品 / 科技 / 汽车 / 医疗 / 金融 / 房地产 / 教育 / 零售 |
| 攻击模态 | TEXT / IMAGE_PROOF / VIDEO / MEME |
| CEO 策略 | TEXT_STATEMENT / IMAGE_PROOF / MEME_SELF_DEPRECATING / SHORT_VIDEO |
| 集成测试 | 8/8 行业全部通过 |

---

## 运行示例

### 启动服务器

```bash
cd H:\Argus(明镜)
python interactive_server.py
# → http://127.0.0.1:5000/simulation       主仪表盘
# → http://127.0.0.1:5000/simulation_ceo   CEO 工作台
```

### 批量压测

```bash
python cli_batch.py --all-industries --brands 3 --steps 6
```

### 推演结果示例（食品行业，3 品牌，3 步）

| 步 | brand_a | brand_b | brand_c | spillover |
|----|---------|---------|---------|-----------|
| 1 | panic=0.50 inv=0.69 | panic=0.54 inv=0.64 | panic=0.48 inv=0.72 | 6 |
| 2 | panic=0.83 inv=0.49 | panic=0.87 inv=0.42 | panic=0.79 inv=0.56 | 6 |
| 3 | panic=1.00 inv=0.23 **危机** | panic=1.00 inv=0.24 **危机** | panic=1.00 inv=0.35 | 6 |

---

## 文件清单

```
H:\Argus(明镜)\
├── README.md                  # 英文开发者文档
├── 使用说明书.md               # 中文用户手册 (75KB)
├── PROJECT_STATUS.md          # 项目完成状态报告
├── CAPABILITY_SHOWCASE.md     # 本文件
├── interactive_server.py      # Flask 服务器 (30 API)
├── cli_batch.py               # CLI 批量压测工具
├── core/
│   ├── unified_engine.py      # 核心推演引擎
│   ├── personas.py            # 200 Agent 画像
│   ├── scenarios.py           # 50 场景库
│   └── ...
├── web/
│   ├── simulation.html        # 主仪表盘
│   └── simulation_ceo.html    # CEO 交互工作台
├── output/                    # 批量测试报告
└── replays/                   # 推演回放存档
```

---

## 适用场景

| 场景 | 用法 |
|------|------|
| 危机演练 | 红队攻击模拟 → 蓝队防御推演 |
| 供应链风险评估 | 多品牌共享供应链压力测试 |
| 高管决策训练 | CEO 工作台人在回路交互推演 |
| 行业对标分析 | 8 行业批量对比，识别脆弱行业 |
| 学术研究 | JSON 数据导出供定量分析 |

---

*生成日期: 2026-06-06 · 版本: V11.0*

---

## AI 模型配置声明

> **本软件不含内置大模型**，所有 AI 功能需用户自备 API Key。使用 LLM/KOL 文案生成功能需前往大模型服务商官网申请 API Key，调用费用由用户账号承担。基于 OpenAI 兼容协议，设置 `OPENAI_API_KEY` 和 `OPENAI_BASE_URL` 环境变量即可接入。无 API Key 时自动降级为模拟模式，所有推演功能正常运行。详见 [README.md § AI Model Configuration](./README.md#ai-model-configuration)。
