# Changelog

All notable changes to 明镜 | Argus will be documented in this file.

---

## [v1.0.0] — 2026-06-06

### Stage S — 发布前完整性检查与补全

- 添加 .gitignore、LICENSE (闭源商用)、CHANGELOG.md、requirements.txt
- run.py 添加 `__version__ = "1.0.0"`
- 清理临时文件与缓存
- deploy.bat 启动提示完善

---

## [v0.9.0] — 2026-06-05

### Stage R — 部署脚本与文档

- 添加 `deploy.bat` 一键部署脚本（Python 环境检查、依赖安装、API Key 配置）
- 添加 `启动.bat` 快捷入口
- 编写 `使用说明书.md` 中文用户手册
- 编写 `README.md` 开发者英文文档

---

## [v0.8.0] — 2026-06-04

### Stage Q — 项目文档

- 编写 `PROJECT_STATUS.md` 完成状态报告
- 编写 `CAPABILITY_SHOWCASE.md` 能力展示文档
- 编写 `社会学预测模拟Agent_系统架构与实施蓝图.md`

---

## [v0.7.0] — 2026-06-03

### Stage P — API 端点完善

- 30 个 REST API 端点全部就绪
- 品牌、供应链、人设、场景、历史、行业、数据等模块完整覆盖
- API 健康检查与错误监控

---

## [v0.6.0] — 2026-06-02

### Stage O — 8 行业集成测试

- 8 行业（食品/科技/汽车/医疗/金融/房地产/教育/零售）集成测试全部通过
- 批量推演验证断供先于危机的设计预期行为
- 生成 17 份批量测试报告

---

## [v0.5.0] — 2026-05-31

### Stage N — 法律引用引擎

- 新增 `core/legal_reference.py` 动态法律引用引擎
- 行业-法律映射表，自动匹配相关法规条款
- 嵌入 legal_compliance 风格人设对话生成

---

## [v0.4.5] — 2026-05-30

### Stage M — 参数校准引擎

- 新增 `core/calibration_engine.py` 基于历史锚点事件的参数自动校准
- 支持三聚氰胺、福岛核泄漏等历史事件作为校准基准
- 盲测验证校准参数泛化能力

---

## [v0.4.0] — 2026-05-29

### Stage L — CLI 批量推演

- 新增 `cli_batch.py` 批量场景推演工具
- 支持交互模式、命令行模式、配置文件模式
- 自动生成 Markdown + JSON 对比报告

---

## [v0.3.5] — 2026-05-28

### Stage K — CEO 交互工作台前端

- 新增 `web/simulation_ceo.html` CEO 决策介入界面
- D3.js 供应链关系拓扑图
- CEO 干预面板，人在回路推演

---

## [v0.3.0] — 2026-05-27

### Stage J — Web 仪表盘前端

- 新增 `web/simulation.html` 主仪表盘
- 品牌面板、拓扑图谱、K线趋势可视化
- Chart.js 实时数据渲染

---

## [v0.2.5] — 2026-05-26

### Stage I — Flask Web 服务器

- 新增 `interactive_server.py` REST API 服务
- 品牌/供应链/人设/场景查询端点
- 推演初始化、逐步执行、CEO 干预 API

---

## [v0.2.0] — 2026-05-24

### Stage H — 交互式推演引擎

- 新增 `core/interactive_engine.py` 人在回路交互引擎
- 支持 pause/resume 和 CEO 决策注入
- `StepResult` 数据结构序列化

---

## [v0.1.5] — 2026-05-23

### Stage G — 主调度器

- 新增 `core/master_scheduler.py` 全局推演调度
- MockLLMEngine / MockMatrixAgents / MockNeo4jGraph 模拟层
- 多品牌并行推演编排

---

## [v0.1.4] — 2026-05-22

### Stage F — 护栏系统

- 新增 `core/guardrail_honeypot.py` 宪法 AI 护栏与蜜罐监控
- `IntentGuardrail` 意图审查：恶意/防御关键词分类
- `HoneypotMonitor` 异常行为检测

---

## [v0.1.3] — 2026-05-21

### Stage E — Meme 引擎

- 新增 `core/meme_engine.py` 网络情绪传播模型
- `Modality` 枚举：纯文本/图片实锤/短视频/Meme
- `MemeContagionEngine` 情绪感染计算
- `CountermeasureEngine` 应对策略引擎

---

## [v0.1.2] — 2026-05-18

### Stage D — 场景库

- 新增 `core/scenarios.py` 50 场景定义
- 恐慌/断供/信任三类事件覆盖所有行业
- 场景检索与分类

---

## [v0.1.1] — 2026-05-16

### Stage C — 人设系统

- 新增 `core/personas.py` 50 人设模板
- 8 行业 × 6 品牌角色定义
- 供应链依赖矩阵

---

## [v0.1.0] — 2026-05-12

### Stage B — 核心推演引擎

- 新增 `core/unified_engine.py` 四层耦合拓扑推演引擎
- 品牌内部 → 同行业竞争 → 供应链网络 → 市场情绪场
- `CEOResponseType` 枚举：文本声明/图片实锤/Meme自黑/短视频
- OpenAI 兼容 API 调用 + 模拟模式自动降级

---

## [v0.0.1] — 2026-05-10

### Stage A — 项目初始化

- 项目骨架搭建
- 四层耦合拓扑架构设计
- `run.py` 统一入口与交互菜单
