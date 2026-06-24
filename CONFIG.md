# 明镜 | Argus — 环境变量配置

## 运行时配置

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `FLASK_DEBUG` | `0` | 设 `1` 开启调试模式（开发用，生产严禁开启） |
| `ARGUS_API_KEY` | `argus-local-dev-key` | 导出/回放端点的 API Key，通过 `X-API-Key` header 传入 |
| `ARGUS_REPLAY_MAX_AGE` | `30` | 回放文件保留天数，超期启动时自动清理 |

## 示例

**开发环境**：
```bash
set FLASK_DEBUG=1
set ARGUS_API_KEY=dev-secret-key
python interactive_server.py
```

**生产部署**：
```bash
set FLASK_DEBUG=0
set ARGUS_API_KEY=<strong_random_key>
set ARGUS_REPLAY_MAX_AGE=90
python interactive_server.py
```

## 前端调用示例

```javascript
// 导出 Excel（脱敏，默认开启）
fetch('/api/export/excel', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-API-Key': ARGUS_API_KEY },
    body: JSON.stringify({
        paths: {...},
        brands: [...],
        step_history: [...],
        spillover_events: [...],
        global_step: 10,
        sanitize: true    // true=脱敏(默认), false=原文
    })
})
```

## 依赖安装

```bash
pip install -r requirements.txt
```
