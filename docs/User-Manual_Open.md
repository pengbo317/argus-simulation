# Argus Interactive Simulation System — User Manual (Open Source Edition)

## 1. System Overview
Argus is an LLM-based sociological prediction simulation system that models the trajectory of complex social events through multi-role dialogue simulation.

### 1.1 Core Capabilities
- **Multi-role Simulation**: Built-in diverse social roles (government, corporate PR, media, public, KOLs)
- **Interactive Decision**: CEO mode allows user intervention at critical junctures
- **Legal Risk Review**: Automatic identification of legal compliance risks
- **Public Sentiment Calibration**: Calibrates results against real-world sentiment data
- **Batch Simulation**: Large-scale parallel scenario testing
- **Replay System**: Complete recording for post-mortem analysis

### 1.2 Technology Stack
- **Backend**: Python Flask + LLM API
- **Frontend**: Vanilla HTML/JavaScript
- **Model Support**: Tencent Hunyuan, DeepSeek, etc.

## 2. Installation

### 2.1 Requirements
- Python 3.8+
- Stable LLM API access
- 4GB+ RAM recommended

### 2.2 Setup
```bash
git clone https://github.com/your-repo/argus-simulation.git
cd argus-simulation
python -m venv venv
venv\Scripts\activate     # Windows
source venv/bin/activate    # Linux/Mac
pip install -r requirements.txt
```

### 2.3 API Configuration
Edit `interactive_server.py`:
```python
LLM_API_KEY = "your-api-key"
LLM_API_BASE = "https://api.example.com"
LLM_MODEL = "hunyuan-lite"
```

## 3. Launch

```bash
python run.py
```
Open `http://localhost:5000/web/simulation.html`

## 4. User Guide

### 4.1 Scenario Selection
Pre-built scenarios including food safety crises, product recalls, environmental incidents, PR crises, data breaches, and more.

### 4.2 CEO Decision Mode
The simulation pauses at critical points for user input:
1. Review latest role dialogues
2. Analyze situation assessment
3. Make strategic decisions
4. Continue simulation to observe outcomes

### 4.3 Batch Mode
```bash
python cli_batch.py --scenarios food_safety --count 10
```

## 5. Output Interpretation
- **Dialogue Flow**: Time-stamped role conversations
- **Sentiment Curve**: Trending heat map
- **Risk Analysis**: Legal/compliance risk annotations
- **Decision Impact**: Quantitative CEO decision effectiveness

## 6. FAQ
- **Stuck simulation**: Check API connectivity and quota
- **Unrealistic dialogue**: Switch model or adjust persona parameters
- **Frontend connection**: Verify CORS settings and port availability

## 7. License
MIT License.

## 联系方式

- 个人微信: pengbo317
- 技术支持: support@argus-sim.com
- 官方网站: https://www.argus-sim.com

