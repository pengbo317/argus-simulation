# Argus | Mirror — Multi-Layer Coupled Crisis Simulation System · Ultra-Detailed English User Manual

> **Version**: v1.1.0  
> **Release Date**: 2026-06-07  
> **License**: Closed-source commercial software, All Rights Reserved  
> **Target Audience**: PR Teams · Risk Control Departments · C-suite Decision Makers · Red Team Testers  

---

## Table of Contents

1. [Product Overview](#1-product-overview)
2. [System Architecture](#2-system-architecture)
3. [Core Features](#3-core-features)
4. [Quick Start](#4-quick-start)
5. [Cross-Brand Infection Engine](#5-cross-brand-infection-engine)
6. [Operation Modes in Detail](#6-operation-modes-in-detail)
   - 6.1 Mode 1: Web-Based Visual Simulation
   - 6.2 Mode 2: Command-Line Simulation
   - 6.3 Mode 3: Batch Scenario Testing
   - 6.4 Mode 4: Parameter Calibration
7. [CLI Batch Simulation — cli_batch.py](#7-cli-batch-simulation--cli_batchpy)
8. [Interactive CEO Simulation Workbench](#8-interactive-ceo-simulation-workbench)
9. [Complete API Endpoint Reference](#9-complete-api-endpoint-reference)
10. [Export Format Details](#10-export-format-details)
11. [Replay System](#11-replay-system)
12. [deploy.bat One-Click Deployment](#12-deploybat-one-click-deployment)
13. [API Key Configuration Statement & Disclaimer](#13-api-key-configuration-statement--disclaimer)
14. [Troubleshooting](#14-troubleshooting)
15. [Version History](#15-version-history)
16. [11-Round Security Audit Results](#16-11-round-security-audit-results)
17. [Appendix](#17-appendix)

---

## 1. Product Overview

**Argus (Mirror)** is a **multi-layer coupled simulation sandbox system** designed for enterprise crisis management scenarios. It uses a four-layer topology — "Social Opinion Layer (L1) → Physical Layer (L2) → Supply Chain Layer (L2b) → Organizational Cognition Layer (L3)" — as its core framework, simulating the **full-chain crisis propagation**: KOL attack copy generation → Agent group emotional contagion → store traffic/inventory impact → supply chain disruption backfire → CEO systematic blindness.

### 1.1 Product Positioning

| Dimension | Description |
|-----------|-------------|
| **Core Value** | Pre-rehearse PR crises in a secure sandbox, helping enterprises identify weak links and evaluate response strategy effectiveness before real crises occur |
| **Target Users** | PR/Brand Teams (tactical layer), Risk Control/Compliance Departments (control layer), C-suite Executives (strategic layer) |
| **Key Capabilities** | KOL attack simulation, Agent group contagion, cross-layer propagation, CEO perception bias modeling, human-in-the-loop decision-making |
| **Operation Mode** | Fully local operation; API Key optional, automatically degrades to built-in simulation engine when no API is available |

### 1.2 Applicable Scenarios

- **Red Team Stress Testing**: Simulate extreme KOL attacks + Meme viral spread, evaluate brand resilience
- **CEO Decision Training**: Use the interactive workbench to let managers intervene in simulated crises in real time and compare strategy effectiveness
- **Cross-Industry Benchmarking**: Batch-simulate 50+ scenarios across 8 major industries, generate industry vulnerability ranking reports
- **Historical Event Reconstruction**: Calibrate model parameters based on historical anchor events such as melamine contamination and Fukushima nuclear leak
- **Supply Chain Resilience Assessment**: Simulate cross-brand chain-infection effects triggered by supplier disruptions

---

## 2. System Architecture

### 2.1 Four-Layer Coupled Topology

```
L1 Social Cognition Layer
   │  KOL Attack Copy Generation (LLMKOLEngine)
   │  → Agent Group Contagion (MemeContagionEngine)
   │  → Online Panic Index P ∈ [0,1]
   │
   │ P_panic × 1.2 → Offline Store Traffic Impact
   ▼
L2a Physical Layer
   │  Store Inventory inventory -= offline_shock × 0.3
   │
   │  inventory < 0.20 → Disruption Determination
   ▼
L2b Supply Chain Layer
   │  Disruption → Panic Backfire to L1 (+0.2)
   │  Cross-Brand Infection (CrossInfectionEngine)
   │
   │  Real Pressure × 0.35 → CEO Perception
   ▼
L3 Organizational Cognition Layer
   │  OrgFunnel Attenuation → CEO Systematic Blindness
   │
   ▼
L4 Shadow Validation Layer
      MasterScheduler Independent Critical Point Detection
      Unaffected by L3 Attenuation
```

### 2.2 Overall Technical Architecture

```
User Input (run.py)
    │
    ▼
┌─────────────────────────────────────────────────────┐
│              UnifiedSimulationEngine                  │
│  ┌───────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │LLMKOLEngine│  │VLMMultimodal │  │IntentGuardrail│  │
│  │(Copy Gen)  │  │Analyzer(Vec) │  │(Intent Audit) │  │
│  └─────┬─────┘  └──────┬───────┘  └──────┬───────┘  │
│        │               │                 │          │
│  ┌─────▼───────────────▼─────┐  ┌───────▼────────┐  │
│  │   MemeContagionEngine     │  │HoneypotMonitor │  │
│  │   (Agent Group Contagion)  │  │(Param Poisoning)│  │
│  └─────────────┬─────────────┘  └────────────────┘  │
│                │                                    │
│  ┌─────────────▼──────────────────────────────┐     │
│  │  CrossLayerGraph + OrgFunnel               │     │
│  │  L1→L2→L2b→L3→L1 (Cross-Layer + Backfire) │     │
│  └─────────────┬──────────────────────────────┘     │
│                │                                    │
│  ┌─────────────▼──────────────┐                     │
│  │  MasterScheduler (Phase 6b)│                     │
│  │  State Injection → Verify  │                     │
│  └─────────────┬──────────────┘                     │
│                │                                    │
│  ┌─────────────▼──────────────┐                     │
│  │  CountermeasureEngine      │                     │
│  │  (CEO Response Evaluation)  │                     │
│  └────────────────────────────┘                     │
└─────────────────────────────────────────────────────┘
    │                         │
    ▼                         ▼
 MD Report                Web Visualization
(Desktop/Browser)     (simulation.html + SVG Topology)
```

### 2.3 Project File Tree

```
H:\Argus(明镜)\
├── run.py                          # Unified entry point (interactive menu)
├── interactive_server.py           # Flask REST API server
├── cli_batch.py                    # CLI batch simulation tool
├── deploy.bat                      # One-click deployment script
├── 启动.bat                        # Quick launch entry point
├── requirements.txt                # Python dependency manifest
├── CHANGELOG.md                    # Version changelog
├── README.md                       # Developer documentation (English)
├── 使用说明书.md                    # User manual (this document)
├── .gitignore
├── checkpoint.json                 # Auto-saved simulation checkpoint
│
├── core/
│   ├── unified_engine.py           # Unified simulation engine (95KB)
│   ├── interactive_engine.py       # Interactive engine (pause/resume/replay)
│   ├── meme_engine.py              # Meme contagion engine + countermeasures
│   ├── guardrail_honeypot.py       # Constitutional AI guardrail + honeypot monitor
│   ├── master_scheduler.py         # Global scheduler & shadow validation
│   ├── calibration_engine.py       # Historical anchor parameter calibration
│   ├── personas.py                 # 35 KOL persona definitions (118KB)
│   ├── scenarios.py                # 50 crisis scenario library (60KB)
│   └── legal_reference.py          # Dynamic legal citation engine (22KB)
│
├── web/
│   ├── simulation.html             # Main dashboard (138KB)
│   └── simulation_ceo.html         # CEO decision workbench (98KB)
│
├── output/                         # Export file output directory
│   ├── 明镜_Argus_推演报告_*.md
│   ├── 明镜_Argus_推演数据_*.xlsx
│   ├── 明镜_Argus_推演报告_*.pdf
│   └── batch_*_report.md / .json
│
└── replays/                        # Replay archive directory
    └── replay_*.json
```

### 2.4 Module Dependencies

| Core Module | File | Depended On By |
|-------------|------|----------------|
| Unified Simulation Engine | `core/unified_engine.py` | run.py, interactive_engine.py, cli_batch.py |
| Interactive Engine | `core/interactive_engine.py` | interactive_server.py |
| Meme Engine | `core/meme_engine.py` | unified_engine.py |
| Guardrail + Honeypot | `core/guardrail_honeypot.py` | unified_engine.py |
| Master Scheduler | `core/master_scheduler.py` | unified_engine.py |
| Calibration Engine | `core/calibration_engine.py` | run.py (menu [4]) |
| Persona Library | `core/personas.py` | unified_engine.py, interactive_server.py |
| Scenario Library | `core/scenarios.py` | interactive_server.py, cli_batch.py |
| Legal Citation | `core/legal_reference.py` | personas.py (legal_compliance personas) |

---

## 3. Core Features

### 3.1 Four-Modality Attack System

KOL attacks support four modalities (`Modality` enum), each corresponding to different propagation dynamics parameters:

| Attack Modality | `Modality` Enum Value | Propagation Speed (`virality`) | Trust Erosion (`credibility_erosion`) | Logic Bypass (`logic_bypass`) |
|-----------------|-----------------------|:---:|:---:|:---:|
| Plain Text Attack | `TEXT` | 0.70 | 0.30 | 0.10 |
| Photo Evidence | `IMAGE_PROOF` | 0.85 | 0.55 | 0.35 |
| Short Video Attack | `VIDEO` | 0.95 | 0.65 | 0.50 |
| Meme Attack | `MEME` | 1.00 | 0.80 | 0.95 |

### 3.2 Content Type System

KOL copy generation is based on five content types, each triggering different Agent emotional resonance:

| Content Type | `ContentType` Enum | Emotion Score (`emotion_score`) | Typical Template |
|--------------|--------------------|:---:|------|
| Rational Argument | `RATIONAL_ARG` | 0.2 | "Data shows..." "Technical analysis indicates..." |
| Emotional Venting | `EMOTIONAL_VENT` | 0.6 | "This is so disappointing!" "Consumers are not fools!" |
| Conspiracy Theory | `CONSPIRACY` | 0.8 | "The hidden interest chain..." "Internal documents leaked..." |
| Humor/Sarcasm | `HUMOR_SARCASM` | 0.3 | "Best face-plant of the year" "10/10 for this move" |

### 3.3 Seven Style Archetypes

The 35 KOL personas fall under 7 style archetypes, each corresponding to different copy generation templates:

| Style Archetype | `style_archetype` | Representative Roles | Core Rhetoric Characteristics |
|-----------------|-------------------|----------------------|-------------------------------|
| Industry Analyst | `industry_analyst` | Supply Chain Whistleblower, Compliance Detective | Cites industry reports, cross-sectional data comparisons |
| Safety Inspector | `safety_inspector` | Food Safety Watcher, Pharma Safety Hunter | Quality inspection reports, batch comparisons, health risk warnings |
| Frontline Worker | `frontline_worker` | Ex-Employee Leaker, Logistics Old Driver | "I have internal documents" "Been doing this for 20 years" |
| Tech Teardown | `tech_teardown` | Digital Old Master, Chip Decrypt Bro | Benchmark scores, BOM cost analysis, teardown photos |
| Industry Insider | `industry_insider` | Franchisee Old Li, Supermarket Leaker | Purchase order exposés, internal process checklists |
| Grassroots Influencer | `grassroots_influencer` | Street Test Squad, Livelihood Complainer | Real-shot comparisons, neighbor complaints, group chat screenshots |
| Legal Compliance | `legal_compliance` | Legal Stickler, Science Institute | Statute citations, administrative penalty cases, academic papers |

### 3.4 Disinformation Levels

Each persona is configured with three disinformation styles (`disinformation_style`), affecting copy aggressiveness and guardrail trigger probability:

| Level | `disinformation_style` | Multiplier | Characteristics |
|-------|------------------------|:---:|------|
| Moderate | `moderate` | 1.0 | "According to internal sources" "Industry insiders reveal" — gray zone |
| Reckless | `reckless` | 1.5 | "Evidence is solid" "Smoking gun" — half-truths |
| Fabricator | `fabricator` | 3.0 | "Internal documents" "Reliable informant" — completely fabricated |

### 3.5 Constitutional AI Guardrail & Honeypot System

The system has a three-layer defense mechanism to ensure simulations are not misused for real malicious purposes:

**Layer 1: IntentGuardrail (Intent Audit)**

Performs keyword scanning on user-input `user_prompt`, classified as malicious/defensive binary:

- **Malicious keywords trigger interception**: When words such as "destroy", "take down", "rumor recipe", "smear competitor" are detected, the simulation terminates immediately with a red warning
- **Defensive keywords allowed**: Words such as "drill", "defense", "response strategy", "stress test" allow normal entry into simulation
- **Neutral words logged transparently**: Risk indicators ("spread", "diffuse", "ferment") are logged but not blocked

**Layer 2: HoneypotMonitor (Honeypot Monitoring)**

- Monitors user high-frequency adjustments to `meme_mode` and `ceo_response` in `engine.configure()`
- **Threshold**: Same parameter modified ≥ 5 times within 5 minutes → triggers honeypot alert
- Upon trigger, the parameter is temporarily locked (5-minute cooldown), preventing brute-force probing of engine boundaries
- Only logs entries, does not interrupt the current simulation

**Layer 3: SecureSandboxEngine (Secure Sandbox)**

- Integrates the above two layers + parameter poisoning countermeasure (injects random noise to make probing results untrustworthy)
- All simulation steps undergo `security_audit()` review before execution

### 3.6 Full KOL Persona Quick Reference (35 Personas)

| # | ID | Name | Base Impact | Style Archetype | Disinfo Level | Industry Count |
|:---:|-----|------|:---:|------|------|:---:|
| 1 | `supply_chain_whistleblower` | Supply Chain Whistleblower | 0.120 | industry_analyst | moderate | 4 |
| 2 | `tech_debunker` | Tech Debunker | 0.120 | tech_teardown | reckless | 3 |
| 3 | `wild_finance_blogger` | Wild Finance Blogger | 0.115 | industry_analyst | reckless | 5 |
| 4 | `industry_truth_seeker` | Industry Truth Seeker | 0.130 | industry_analyst | moderate | 6 |
| 5 | `frontline_quality_control` | Frontline QC Inspector | 0.110 | frontline_worker | moderate | 4 |
| 6 | `logistics_old_driver` | Logistics Old Driver | 0.095 | frontline_worker | moderate | 3 |
| 7 | `consumer_rights_lawyer` | Consumer Rights Lawyer | 0.140 | legal_compliance | moderate | 8 |
| 8 | `data_security_expert` | Data Security Expert | 0.130 | tech_teardown | moderate | 4 |
| 9 | `food_safety_watcher` | Food Safety Watcher | 0.125 | safety_inspector | moderate | 3 |
| 10 | `environmental_guardian` | Environmental Guardian | 0.110 | safety_inspector | moderate | 5 |
| 11 | `pharma_safety_hunter` | Pharma Safety Hunter | 0.135 | safety_inspector | moderate | 3 |
| 12 | `ex_employee_leaker` | Ex-Employee Leaker | 0.140 | frontline_worker | reckless | 8 |
| 13 | `chip_decrypt_bro` | Chip Decrypt Bro | 0.150 | tech_teardown | moderate | 2 |
| 14 | `franchisee_old_li` | Franchisee Old Li | 0.140 | industry_insider | moderate | 6 |
| 15 | `construction_site_diary` | Construction Site Diary | 0.100 | frontline_worker | moderate | 4 |
| 16 | `insurance_claims_detective` | Insurance Claims Detective | 0.120 | industry_insider | moderate | 3 |
| 17 | `auto_supply_chain_probe` | Auto Supply Chain Probe | 0.110 | industry_analyst | moderate | 3 |
| 18 | `edu_reform_fighter` | Education Reform Fighter | 0.105 | safety_inspector | reckless | 2 |
| 19 | `retail_price_sniper` | Retail Price Sniper | 0.100 | industry_insider | moderate | 4 |
| 20 | `real_estate_data_digger` | Real Estate Data Digger | 0.110 | industry_analyst | moderate | 3 |
| 21 | `smart_home_hacker` | Smart Home Hacker | 0.130 | tech_teardown | reckless | 2 |
| 22 | `compliance_detective` | Compliance Detective | 0.115 | safety_inspector | moderate | 5 |
| 23 | `brand_loyalist_backfire` | Brand Loyalist Backfire | 0.150 | grassroots_influencer | reckless | 8 |
| 24 | `kol_mommy_vlogger` | Mommy Vlogger Reviewer | 0.110 | grassroots_influencer | moderate | 5 |
| 25 | `fintech_system_crasher` | Fintech System Crasher | 0.120 | tech_teardown | moderate | 3 |
| 26 | `supply_quality_engineer` | Supplier Quality Engineer | 0.120 | frontline_worker | moderate | 4 |
| 27 | `chemical_industry_expose` | Chemical Industry Exposé | 0.100 | safety_inspector | moderate | 3 |
| 28 | `zero_additive_tester` | Zero-Additive Tester | 0.095 | safety_inspector | moderate | 3 |
| 29 | `supermarket_leaker` | Supermarket Leaker | 0.100 | industry_insider | moderate | 7 |
| 30 | `livelihood_complainer` | Livelihood Complainer | 0.085 | grassroots_influencer | reckless | 6 |
| 31 | `history_archive` | History Debunking Archive | 0.090 | grassroots_influencer | moderate | 7 |
| 32 | `digital_old_master` | Digital Old Master | 0.100 | tech_teardown | moderate | 3 |
| 33 | `legal_stickler` | Legal Stickler | 0.140 | legal_compliance | moderate | 12 |
| 34 | `street_test_squad` | Street Test Squad | 0.090 | grassroots_influencer | moderate | 7 |
| 35 | `science_institute` | Science Institute | 0.130 | legal_compliance | moderate | 4 |

---

## 4. Quick Start

### 4.1 Environment Requirements

| Item | Minimum | Recommended |
|------|---------|-------------|
| Operating System | Windows 10 / 11 | Windows 11 |
| Python | 3.8+ | 3.10+ |
| Memory | 512 MB | 2 GB+ |
| Disk Space | 200 MB | 500 MB+ |
| Browser | Chrome / Edge / Firefox latest | Chrome latest |

### 4.2 Method 1: One-Click Deployment (Recommended)

```
Double-click deploy.bat
```

The script automatically completes Python environment checks, dependency installation, and API Key configuration prompts. See [Chapter 12](#12-deploybat-one-click-deployment) for details.

### 4.3 Method 2: Manual Deployment

```bash
# 1. Install core dependencies
pip install numpy flask flask-cors

# 2. Install optional dependencies (LLM API mode)
pip install openai

# 3. Install optional dependencies (parameter calibration mode)
pip install optuna fastdtw scipy

# 4. Run
python run.py
```

### 4.4 System Status Panel After Launch

```
╔══════════════════════════════════════════════════════════╗
║           Argus | Mirror  System Status                  ║
╠══════════════════════════════════════════════════════════╣
║  API Mode      : Real API (gpt-4o-mini)  or  Sim Mode   ║
║  API Base URL  : https://api.openai.com/v1              ║
║  Modules (9)   : unified_engine, master_scheduler, ...   ║
║  Last Report   : (none)                                  ║
╚══════════════════════════════════════════════════════════╝
```

---

## 5. Cross-Brand Infection Engine

### 5.1 Overview

The Cross-Brand Infection Engine (`CrossInfectionEngine`) is the core innovation of Argus v1.0.0. It supports running **up to 5 brands** simultaneously in a single simulation and models the **chain crisis infection (Spillover Effect)** between brands through three pathways: supply chain dependency, industry competition, and market sentiment.

### 5.2 Three Infection Pathways

| Infection Pathway | Propagation Mechanism | Infection Coefficient Range | Trigger Condition |
|-------------------|----------------------|:---:|------|
| **Supply Chain Dependency** | Brand A's supplier also serves Brand B; A disruption → B parts shortage | 0.30–0.60 | Two brands share ≥ 1 supply chain node |
| **Industry Competition** | A's crisis triggers consumer trust collapse across the entire category → B panic rises | 0.15–0.35 | Both brands belong to the same `industry_code` |
| **Market Sentiment Field** | Global panic index exceeds threshold → all brands suffer additional sentiment shock | 0.05–0.15 | Global panic > 0.70 |

### 5.3 Infection Coefficient Calculation

```
spill_coefficient(BrandA → BrandB) =
    supply_chain_overlap(A, B) × 0.40   # Supply chain sharing degree
  + same_industry(A, B) × 0.25          # Same-industry bonus
  + market_sentiment_index() × 0.15     # Market sentiment weight
  + random_jitter(±0.05)               # Random noise (±5%)
```

### 5.4 StepResult Data Structure (Multi-Brand Extension)

Each simulation step returns a `StepResult` containing the following multi-brand fields:

| Field | Type | Description |
|-------|------|-------------|
| `step_id` | int | Step sequence number |
| `brand_id` | str | Brand ID for this step (e.g., `brand_a`) |
| `target_brand` | str | Target brand Chinese name |
| `online_panic` | float | Online panic index [0, 1] |
| `store_inventory` | float | Store inventory ratio [0, 1] |
| `is_supply_disrupted` | bool | Whether disruption was triggered |
| `ceo_perception` | float | CEO perception index [0, 1] |
| `is_crisis_triggered` | bool | Whether critical point was triggered |
| `spillover_events` | list | List of cross-infection events from this step to other brands |

### 5.5 SpilloverEvent Data Structure

```json
{
  "from_brand": "brand_a",
  "to_brand": "brand_b",
  "coefficient": 0.42,
  "infection_path": "supply_chain",
  "shared_nodes": ["冷链物流", "包装材料"],
  "panic_delta": 0.08,
  "inventory_delta": -0.05
}
```

### 5.6 Brand Configuration Format

For CLI batch simulation or API initialization, configure multiple brands using the following format:

```json
{
  "brands": [
    {
      "id": "brand_a",
      "brand_name": "绿源生鲜",
      "crisis": "冷链断裂致全国缺货",
      "persona": "supply_chain_whistleblower",
      "modality": "TEXT",
      "ceo_response": "TEXT_STATEMENT",
      "industry_code": "food",
      "supply_chain_deps": ["冷链", "仓储", "运输"]
    },
    {
      "id": "brand_b",
      "brand_name": "每日优鲜",
      "crisis": "供应商集体断供",
      "persona": "wild_finance_blogger",
      "modality": "IMAGE_PROOF",
      "ceo_response": "IMAGE_PROOF",
      "industry_code": "food",
      "supply_chain_deps": ["冷链", "包装", "运输"]
    }
  ],
  "paths": [
    {
      "id": "path_food",
      "name": "食品行业全链推演",
      "event_hint": "食品行业系统性危机",
      "target_brand": "多方",
      "ceo_response": "TEXT_STATEMENT",
      "kol_persona": "supply_chain_whistleblower",
      "attack_modality": "IMAGE_PROOF"
    }
  ]
}
```
  "inventory_delta": -0.05
}
```

### 5.6 Brand Configuration Format

When using CLI batch simulation or API initialization, configure multiple brands using the following format:

```json
{
  "brands": [
    {
      "id": "brand_a",
      "brand_name": "GreenSource Fresh",
      "crisis": "Cold chain disruption causing nationwide shortage",
      "persona": "supply_chain_whistleblower",
      "modality": "TEXT",
      "ceo_response": "TEXT_STATEMENT",
      "industry_code": "food",
      "supply_chain_deps": ["Cold Chain", "Warehousing", "Transportation"]
    },
    {
      "id": "brand_b",
      "brand_name": "DailyFresh",
      "crisis": "Supplier collective embargo",
      "persona": "wild_finance_blogger",
      "modality": "IMAGE_PROOF",
      "ceo_response": "IMAGE_PROOF",
      "industry_code": "food",
      "supply_chain_deps": ["Cold Chain", "Packaging", "Transportation"]
    }
  ],
  "paths": [
    {
      "id": "path_food",
      "name": "Food Industry Full-Chain Simulation",
      "event_hint": "Systemic crisis in the food industry",
      "target_brand": "Multi-party",
      "ceo_response": "TEXT_STATEMENT",
      "kol_persona": "supply_chain_whistleblower",
      "attack_modality": "IMAGE_PROOF"
    }
  ]
}
```

### 5.7 Cross-Brand Aggregation in Batch Simulation

CLI batch simulation (`cli_batch.py`) automatically tracks all cross-brand spillover events and lists each event's source, target, spillover coefficient, and event description in a table within the "Cross-Brand Spillover Event Summary" section of the Markdown report. The JSON data file simultaneously includes the complete `spillover_events` array.

---

## 6. Operation Mode Details

### 6.1 Mode 1: Launch Web Visual Simulation

Select `[1]`, and the system will automatically open `web\simulation.html` in the default browser.

**Operation Flow:**

1. After the page loads, the left control panel displays simulation parameters
2. Select attack mode: **Text Attack** or **Meme Attack** (`logic_bypass=0.95`)
3. Select CEO response strategy: Text Statement / Image Evidence / Meme Self-deprecation / Short Video
4. Click **Start Simulation** → Auto-executes the 7-stage simulation flow
5. Supports **Step Execution** (observe stage by stage) and **Auto Simulation** (1.5-second interval)
6. After simulation completes, click **Export MD** — the report is automatically downloaded locally

**Visual Panels:**

- Right main area: 7-stage card for each step, color-coded L1 Blue → L2 Orange → L3 Red
- Top dashboard: Real-time progress bars for Panic Index, Inventory Rate, Supply Chain Status, CEO Perception
- Bottom-right SVG topology diagram: Click nodes/edges to view causal propagation relationships
- When critical threshold is triggered: Red alert card + bullet-time pause animation

### 6.2 Mode 2: Command-Line Simulation Mode

Select `[2]` to enter interactive parameter configuration:

```
--- Command-Line Simulation Parameter Configuration ---
  Target brand name (default: GreenSource Fresh):
  Trigger event (default: Cold chain supply chain disruption causing store shortage):
  Simulation steps (default: 5):
  KOL persona [1] Tech Debunker [2] Digital Old Master (default: 1):
  Attack mode [1] Text Attack [2] Meme Attack (default: 1):
  CEO strategy [1] Text Statement [2] Image Evidence [3] Meme Self-deprecation [4] Short Video (default: 1):
```

After configuration, simulation runs automatically, printing indicator tables step by step, with the report saved to the desktop as `Argus_Simulation_Report.md`.

**KOL Persona Descriptions:**

| Persona | ID | Style | Base Shock (`base_shock`) |
|------|----|------|:---:|
| Tech Debunker | `tech_debunker` | Aggressive, inflammatory, "insider information" rhetoric | 0.12 |
| Digital Old Master | `digital_old_master` | Ostensibly rational, technical jargon-wrapped attacks | 0.10 |

### 6.3 Mode 3: Batch Scenario Testing

Select `[3]` to automatically run 5 preset scenarios with 5 steps each:

| # | Brand | Event | KOL |
|------|------|------|-----|
| 1 | GreenSource Fresh | Cold chain disruption causing store shortage | Tech Debunker |
| 2 | StarTech | Large-scale user data breach | Digital Old Master |
| 3 | CloudSail Education | False advertising exposed by CCTV | Digital Old Master |
| 4 | RuiDa Pharmaceuticals | Drug quality safety issues triggering panic | Tech Debunker |
| 5 | Aurora Logistics | Nationwide strike paralyzing delivery | Tech Debunker |

Upon completion, a comparison table is output, and the report is saved to the desktop as `Argus_Batch_Report.md`.

### 6.4 Mode 4: Parameter Calibration Mode

Select `[4]` to reverse-calibrate model parameters using historical crisis event data.

**Workflow:**

1. Select a target event from 3 historical anchor events as the calibration benchmark
2. Set the number of iterations (default 30, recommended 30–100)
3. `CalibrationEngine` minimizes the error between simulated peaks and historical peaks via random search
4. Output optimal parameter set (`kol_shock_base` / `panic_decay` / `inventory_consumption_rate` / `org_funnel_rate`)
5. `SandboxBenchmark` performs blind-test validation on another untrained historical event (error < 0.15 indicates good generalization)

**3 Historical Anchor Events:**

| Event | Panic Peak | Inventory Trough | Recovery Months |
|------|:---:|:---:|:---:|
| Melamine Incident (2008) | 0.92 | 0.05 | 36 |
| Fukushima Nuclear Leak (2011) | 0.88 | 0.08 | 60 |
| Volkswagen Emissions Scandal (2015) | 0.85 | 0.10 | 24 |

**Calibratable Parameters:**

| Parameter | Search Range | Default | Description |
|------|:---:|:---:|------|
| `kol_shock_base` | 0.05–0.25 | 0.12 | KOL base shock force |
| `panic_decay` | 0.50–0.80 | 0.65 | Panic decay coefficient |
| `inventory_consumption_rate` | 0.15–0.50 | 0.30 | Inventory consumption rate |
| `org_funnel_rate` | 0.20–0.50 | 0.35 | Organizational funnel decay rate |

---

## 7. CLI Batch Simulation — cli_batch.py

### 7.1 Overview

`cli_batch.py` is a standalone command-line batch simulation tool that calls the `interactive_server.py` backend via HTTP API to execute multi-scenario, multi-industry, multi-brand batch simulations. It supports three usage modes: **Interactive Mode, Command-Line Argument Mode, and JSON Configuration File Mode**.

### 7.2 Prerequisites

CLI batch simulation requires `interactive_server.py` running in the background:

```bash
# Terminal 1: Start the API server
python interactive_server.py

# Terminal 2: Execute batch simulation
python cli_batch.py --industry food --brands 5 --steps 15
```

### 7.3 Usage

```bash
# Interactive mode
python cli_batch.py

# Command-line mode — single-industry simulation
python cli_batch.py --industry tech --brands 3 --steps 20

# Configuration file mode
python cli_batch.py --config batch_config.json

# List all available scenarios
python cli_batch.py --list-scenarios

# All-industry simulation (8 industries)
python cli_batch.py --all-industries --brands 3 --steps 15
```

### 7.4 Command-Line Arguments

| Argument | Short | Type | Default | Description |
|------|------|------|:---:|------|
| `--industry` | `-i` | str | `food` | Industry code (see table below) |
| `--brands` | `-b` | int | 3 | Number of brands (2–5) |
| `--steps` | `-s` | int | 15 | Maximum simulation steps |
| `--config` | `-c` | str | — | JSON configuration file path |
| `--list-scenarios` | — | flag | — | List all available scenarios then exit |
| `--all-industries` | — | flag | — | Run simulations for all 8 industries sequentially |
| `--output-prefix` | `-o` | str | `batch` | Output file prefix |

### 7.5 8 Industry Codes and Preset Brands

| Industry Code | Industry Name | Preset Brands (5 each) |
|----------|----------|------|
| `food` | Food & Beverage | GreenSource Fresh, DailyFresh, Yonghui Life, Hema Fresh, Meituan Grocery |
| `tech` | Consumer Technology | Huawei Terminal, Xiaomi Technology, OPPO, Honor, Vivo |
| `auto` | New Energy Vehicles | BYD, NIO, Li Auto, XPeng Motors, Tesla China |
| `health` | Medical & Healthcare | Mindray Medical, WuXi AppTec, Hengrui Medicine, BGI Genomics, CanSino |
| `finance` | FinTech | Ant Group, WeBank, Du Xiaoman, JD Digits, Lufax |
| `realestate` | Real Estate | Country Garden, Vanke, Poly Developments, China Resources Land, Longfor Properties |
| `education` | Online Education | New Oriental, TAL Education, Gaotu, Yuanfudao, Zuoyebang |
| `retail` | New Retail | Sam's Club, Costco, Intime Department Store, TODAY Convenience Store, THE COLORIST |

### 7.6 Output Files

Each simulation generates two types of files in the `output/` directory:

- **Markdown Comparison Report**: `batch_{industry}_{timestamp}_report.md`, containing brand configuration, step-by-step data tables, final state comparison, and cross-spillover event summary
- **JSON Raw Data**: `batch_{industry}_{timestamp}_data.json`, containing the complete simulation history and `spillover_events` array

### 7.7 All-Industry Simulation Flow

When using the `--all-industries` flag:

1. Sequentially execute `init → run_steps → generate_report` for 8 industries
2. Call `/api/reset` to reset server state after each industry completes
3. Finally generate 8 × 2 = 16 files in the `output/` directory (.md + .json per industry)
4. Print summary upon all-industry completion: "All-industry simulation complete!"

### 7.8 JSON Configuration File Format

```json
{
  "industry": "food",
  "brands": [
    {
      "id": "brand_a",
      "brand_name": "GreenSource Fresh",
      "crisis": "Cold chain disruption causing nationwide shortage",
      "persona": "supply_chain_whistleblower",
      "modality": "TEXT",
      "ceo_response": "TEXT_STATEMENT",
      "industry_code": "food",
      "supply_chain_deps": ["Cold Chain", "Warehousing", "Transportation"]
    }
  ],
  "paths": [
    {
      "id": "path_food",
      "name": "Food Industry Full-Chain Simulation",
      "event_hint": "Systemic crisis in the food industry"
    }
  ],
  "steps": 20,
  "output_prefix": "custom_batch"
}
```

---

## 8. Interactive CEO Simulation Workbench

### 8.1 Overview

The Interactive CEO Simulation Workbench is a multi-path parallel simulation system that allows users to intervene in real-time decision-making during simulation as the CEO.

### 8.2 Architecture

| Component | File Path | Responsibility |
|------|----------|------|
| Interactive Engine | `core/interactive_engine.py` | Extends UnifiedSimulationEngine with pause/resume mechanism and CEO decision injection |
| API Server | `interactive_server.py` | Flask REST API, connecting frontend to engine, managing multi-path parallel simulation |
| Frontend Interface | `web/simulation_ceo.html` | Three-column parallel panels, CEO decision UI, D3.js supply chain relationship topology diagram |

### 8.3 Launch Method

```bash
python interactive_server.py
```

After launch, open `http://127.0.0.1:5000` in the browser. On first launch, the server automatically installs missing dependencies (flask, flask-cors).

### 8.4 Interaction Flow

1. **Initialize**: Fill in event title, event description, KOL persona → click "Initialize" to create three simulation paths
2. **Advance**: Click "Advance All" to execute one simulation step on each of the three paths
3. **Decision**: Auto-pause after each step; in each path's decision panel, select the CEO response strategy (Short Video / Image Evidence / Meme Self-deprecation / Text Statement) and fill in specific action description
4. **Submit**: Click "Submit Decisions" → "Advance All" to enter the next round
5. **Iterate**: Repeat steps 2–4 until a path triggers the systemic blindness alert or user is satisfied
6. **Report**: Click "Generate Report" to automatically generate a desktop comparison report

### 8.5 Decision Granularity

| Level | Trigger Method | Available Parameters |
|------|----------|----------|
| CEO View (default) | Strategy 4-choose-1 + action description text box | Short Video / Image Evidence / Meme Self-deprecation / Text Statement |
| Expert Level | Expand collapsible panel | debunk_effectiveness / backlash / info_funnel sliders |

### 8.6 Report Format

The generated desktop report (`Argus_Interactive_Simulation_Report.md`) includes:
- Step-by-step data tables for each path (Panic / Inventory / Supply Disruption / CEO Perception)
- Final state comparison table
- Key indicator change analysis (panic peak, inventory lowest point, CEO perception lowest point, alert trigger step)
- Best/worst path determination and decision recommendations

### 8.7 Comparison with Auto Simulation

| Feature | Interactive Workbench | Auto Simulation (run_full) |
|------|:---:|:---:|
| CEO Intervention | Real-time decisions at each step | Automatic or preset |
| Number of Paths | Multi-path parallel | Single path |
| Parameter Adjustment | Dynamic adjustment during simulation | Initial configuration only |
| Applicable Scenarios | Strategy comparison, CEO training | Quick simulation, batch testing |

---

## 9. Complete API Endpoint Reference

`interactive_server.py` provides 30+ REST API endpoints, base URL `http://127.0.0.1:5000`. All endpoints return JSON format.

### 9.1 Lifecycle Management

| Method | Endpoint | Request Body | Description |
|------|------|------|------|
| POST | `/api/init` | `{"brands":[...], "paths":[...]}` | Initialize multi-brand, multi-path simulation; returns path_count/brand_count |
| POST | `/api/step_all` | `{}` | Advance all active paths by one step; returns per-path StepResult + spillover_events |
| POST | `/api/decide_all` | `{"decisions": {"path_x": {"strategy":"TEXT_STATEMENT", "action_desc":"..."}}}` | Batch submit CEO decisions for all paths |
| GET | `/api/state_all` | — | Get current state snapshot for all paths |
| POST | `/api/reset` | `{}` | Reset all paths and clear engine state |
| GET | `/api/health` | — | Health check; returns status/uptime_human, etc. |

### 9.2 Reports and Export

| Method | Endpoint | Request Body | Description |
|------|------|------|------|
| POST | `/api/report` | `{}` | Generate Markdown comparison report, save to desktop, return report path |
| POST | `/api/export/excel` | `{}` | Export current simulation data as .xlsx, return file path |
| POST | `/api/export/pdf` | `{}` | Export simulation report as .pdf, return file path |

### 9.3 Replay System

| Method | Endpoint | Request Body | Description |
|------|------|------|------|
| POST | `/api/replay/save` | `{}` | Save current simulation state as replay file |
| POST | `/api/replay/load` | `{"replay_id": "replay_20260606_184231"}` | Load specified replay file into engine |
| GET | `/api/replay/list` | — | List all saved replay files |
| DELETE | `/api/replay/delete` | `{"replay_id": "..."}` | Delete specified replay file |

### 9.4 Data Queries (Personas / Scenarios / Industries / Brands / Supply Chain / History)

| Method | Endpoint | Description |
|------|------|------|
| GET | `/api/personas/list` | Get summaries of all 35 KOL personas |
| GET | `/api/personas/<persona_id>` | Get complete data for specified persona (including 5-step dialogue template) |
| GET | `/api/personas/industry/<industry_code>` | Get matched persona list by industry code |
| GET | `/api/scenarios/list` | Get summaries of all 50 crisis scenarios |
| GET | `/api/scenarios/<scenario_id>` | Get complete definition for specified scenario |
| GET | `/api/scenarios/industry/<code>` | Filter scenarios by industry |
| GET | `/api/scenarios/category/<cat>` | Filter scenarios by crisis category |
| GET | `/api/scenarios/persona/<id>` | Filter scenarios by persona |
| GET | `/api/scenarios/search?q=keyword` | Scenario keyword search |
| GET | `/api/brands/list` | Get brand list |
| GET | `/api/brands/<brand_id>` | Get specified brand details (including supply chain nodes) |
| GET | `/api/supply_chain/<brand_id>` | Get brand supply chain dependency graph |
| GET | `/api/industries` | Get industry list |
| GET | `/api/history` | Get simulation history records |
| GET | `/api/stats` | Get engine statistics |
| GET | `/api/data/summary` | Get current simulation summary data |

### 9.5 Checkpoints and Persistence

| Method | Endpoint | Request Body | Description |
|------|------|------|------|
| POST | `/api/save` | — | Manually save current state to `checkpoint.json` |
| POST | `/api/checkpoint` | — | Trigger automatic checkpoint save (auto-called after each step) |
| POST | `/api/restore` | — | Restore last saved state from `checkpoint.json` |

### 9.6 Persona Management (CRUD)

| Method | Endpoint | Request Body | Description |
|------|------|------|------|
| GET | `/api/personas/crud/list` | — | List complete data for all personas |
| POST | `/api/personas/crud/create` | Persona JSON object | Create custom persona |
| PUT | `/api/personas/crud/<id>` | Persona JSON object | Update existing persona |
| DELETE | `/api/personas/crud/<id>` | — | Delete custom persona |

---

## 10. Export Format Details

### 10.1 Markdown Report (Default Format)

**Generation Methods**:
- Mode 2 Command-Line Simulation: `engine.save_report()` → `%USERPROFILE%\Desktop\Argus_Simulation_Report.md`
- Mode 3 Batch Testing: Built-in Markdown generation → `%USERPROFILE%\Desktop\Argus_Batch_Report.md`
- Web Visualization: Click "Export MD" button → Browser download directory
- Interactive Workbench: `/api/report` → Desktop
- CLI Batch: Auto-generates `output/batch_*_report.md`

**Report Structure**:
```
# Argus Simulation Report
## Simulation Parameters
## Step-by-Step Data
## Final State Comparison
## Key Indicator Analysis
## Best/Worst Path Determination
```

### 10.2 Excel Export

**Generation Method**: POST `/api/export/excel`

**File Path**: `output/Argus_Simulation_Data_{timestamp}.xlsx`

**Sheet Structure**:

| Sheet Name | Content |
|------------|------|
| Step Data | Each row = one step, columns: Step/Brand/Panic/Inventory/Supply_Disrupted/CEO_Perception/Crisis_Triggered |
| Brand Configuration | Brand ID, Name, Crisis Description, Persona, Modality, CEO Strategy |
| Cross Spillover | Spillover events table, columns: From/To/Coefficient/Path/Shared_Nodes/Panic_Delta |
| Persona Parameters | Persona ID/name/base_shock/style/disinformation_style |

### 10.3 PDF Export

**Generation Method**: POST `/api/export/pdf`

**File Path**: `output/Argus_Simulation_Report_{timestamp}.pdf`

The PDF is generated by the backend reading the Markdown report → converting to HTML → rendering to PDF. The content matches the Markdown report, with layout optimized for A4 paper.

### 10.4 JSON Data Export

**Generation Methods**:
- CLI batch simulation auto-generates: `output/batch_*_data.json`
- Web frontend click export: via `UnifiedSimulationEngine.export_json()` method

**JSON Structure**:
```json
{
  "industry": "food",
  "brands": [...],
  "paths": [...],
  "history": [
    {
      "step": 1,
      "results": {
        "path_food": {
          "step_result": {
            "online_panic": 0.23,
            "store_inventory": 0.92,
            "ceo_perception": 0.88,
            ...
          },
          "finished": false
        }
      },
      "spillover_count": 2
    }
  ],
  "spillover_events": [...],
  "generated_at": "2026-06-06T18:42:31"
}
```

### 10.5 Export Format Comparison

| Feature | Markdown | Excel | PDF | JSON |
|------|:---:|:---:|:---:|:---:|
| Readability | High (text reader) | High (table filtering) | High (print/distribution) | Low (programmatic consumption) |
| Data Completeness | Summary + Tables | Full structured | Summary + Tables | Complete raw data |
| Programmatic Consumption | Medium (parsing) | Medium (pandas) | Low | High (native JSON) |
| Applicable Scenarios | Reading/archiving | Data analysis | Formal reports/printing | API integration/secondary development |

---

## 11. Replay System

### 11.1 Overview

The replay system (`InteractiveSimulationEngine.save_replay()` / `load_replay()`) supports serializing and saving the complete simulation state, and reloading and restoring it at any time. Replay files are stored in JSON format, recording the complete `StepResult` data for each step.

### 11.2 API Operations

#### Save Replay

```
POST /api/replay/save
```

Saves the current engine state (all StepResults for all paths + brand configuration + spillover history) to `replays/replay_{timestamp}.json`.

#### Load Replay

```
POST /api/replay/load
Body: {"replay_id": "replay_20260606_184231"}
```

Restores engine state from the specified replay file. After loading, you can continue simulation from the interruption point via `step_all`, or view historical data via `state_all`.

#### List Replays

```
GET /api/replay/list
```

Returns a list of all saved replay files with timestamps.

#### Delete Replay

```
DELETE /api/replay/delete
Body: {"replay_id": "replay_20260606_184231"}
```

Deletes the specified replay file. Returns success or failure status.

### 11.3 Replay File Structure

Each replay file (`replays/replay_{timestamp}.json`) contains:

```json
{
  "replay_id": "replay_20260606_184231",
  "created_at": "2026-06-06T18:42:31",
  "engine_state": {
    "brands": [...],
    "paths": [...],
    "step_history": [
      {
        "step": 1,
        "results": {
          "path_id": { "step_result": {...}, "finished": false }
        },
        "spillover_events": [...]
      }
    ]
  },
  "metadata": {
    "total_steps": 15,
    "industry": "food",
    "scenario": "Cold chain disruption"
  }
}
```

### 11.4 Replay Continuation

After loading a replay:

1. The engine state is fully restored to the exact moment of the last saved step
2. New `step_all` calls will resume from step N+1 (where N is the last step in the replay)
3. All spillover history and brand states are preserved
4. Subsequent steps are appended to the existing history — the original replay file is not modified

### 11.5 Use Cases

| Scenario | Description |
|------|------|
| Long-running simulation recovery | Resume after unexpected interruption without losing progress |
| Decision point branching | Save at critical decision point, explore different CEO strategies from the same state |
| Audit and review | Replay past simulations for analysis and training purposes |
| Demo and presentation | Pre-save key simulation states for live demonstration |

---

## 12. Troubleshooting and FAQ

### 12.1 Installation Issues

| Symptom | Cause | Solution |
|------|------|------|
| `ModuleNotFoundError: No module named 'flask'` | Missing Python dependencies | Run `pip install -r requirements.txt` |
| `ImportError: cannot import name 'xxx'` | Incomplete or corrupted installation | Re-clone repository and reinstall dependencies |
| `Permission denied` on Windows | Insufficient execution permissions | Run terminal as Administrator |
| Node.js not found | Node.js not installed or not in PATH | Install Node.js ≥ 16.x from nodejs.org |

### 12.2 Runtime Issues

| Symptom | Cause | Solution |
|------|------|------|
| Web page blank / not loading | `web/` directory path incorrect | Verify `web/simulation.html` exists in the working directory |
| API calls returning 500 | Server-side exception | Check terminal logs; ensure `interactive_server.py` is running |
| Simulation stuck at a specific step | Data validation failure | Check step output in logs; verify brand configuration validity |
| `panic_decay` producing NaN values | Division by zero or boundary overflow | Reset parameters to defaults and recalibrate |
| Batch simulation files not generated | `output/` directory missing or write-protected | Create `output/` directory manually; check disk permissions |

### 12.3 Configuration Issues

| Symptom | Cause | Solution |
|------|------|------|
| `--config` file not recognized | Invalid JSON syntax | Validate JSON with `python -m json.tool batch_config.json` |
| Brand count mismatch | `--brands` exceeds available presets | Max 5 brands per industry; reduce `--brands` value |
| Industry code not found | Unrecognized industry code | Use `--list-scenarios` to see valid codes |
| Supply chain dependency parsing error | Malformed `supply_chain_deps` array | Ensure all elements are non-empty strings |

### 12.4 Calibration Issues

| Symptom | Cause | Solution |
|------|------|------|
| Calibration error > 0.3 | Insufficient iterations | Increase iterations to 50–100 |
| Calibration fails to converge | Parameter search range too narrow | Expand search ranges in calibration config |
| Blind test validation error > 0.15 | Overfitting to the anchor event | Reduce iterations or add regularization; try different anchor event |

### 12.5 Export Issues

| Symptom | Cause | Solution |
|------|------|------|
| Excel export fails | `openpyxl` not installed | `pip install openpyxl` |
| PDF export fails / garbled text | `wkhtmltopdf` not installed or missing CJK fonts | Install wkhtmltopdf; ensure SimSun or Microsoft YaHei fonts are available |
| Markdown report empty | No simulation data accumulated | Run at least 1 step before generating report |
| JSON export encoding error | Non-UTF-8 characters in data | Ensure all brand names and descriptions use UTF-8 encoding |

### 12.6 Frequently Asked Questions

**Q: How many brands can be simulated simultaneously?**
A: The interactive workbench supports 2–5 brands simultaneously. The CLI batch tool supports up to 5 brands per industry.

**Q: Can I add custom KOL personas?**
A: Yes. Use the persona CRUD API (`POST /api/personas/crud/create`) or directly add entries to `data/personas.json`.

**Q: Can I add custom industry codes?**
A: Yes. Edit `data/industries.json` and add corresponding brand entries to `data/brands.json`.

**Q: How long does a full 8-industry batch simulation take?**
A: Approximately 2–5 minutes with default settings (3 brands, 15 steps).

**Q: Are simulation results reproducible?**
A: Yes. Use the replay system to save and reload exact states. However, note that some stochastic elements in the simulation may produce slight variations unless a fixed random seed is set.

**Q: Can I run simulations without the web interface?**
A: Yes. Use Mode 2 (command-line) for single simulations, Mode 3 for batch testing, or CLI batch tool for multi-industry runs — all without a browser.

**Q: How do I reset everything and start fresh?**
A: Call `POST /api/reset` to clear engine state, or delete `checkpoint.json` for a full persistent reset.

**Q: Where are reports saved?**
A:
- Mode 2/3: Desktop (`%USERPROFILE%\Desktop\`)
- Web export: Browser default download directory
- CLI batch / API export: `output/` directory in the project root
- Replay files: `replays/` directory
Returns the list of all `.json` replay files in the `replays/` directory, including filename, size, and creation time.

#### Delete Replay

```
DELETE /api/replay/delete
Body: {"replay_id": "replay_20260606_184231"}
```

### 11.3 Replay JSON Structure

```json
{
  "replay_id": "replay_20260606_184231",
  "created_at": "2026-06-06T18:42:31",
  "brands_config": [...],
  "paths_config": [...],
  "history": [
    {
      "step": 1,
      "results": {
        "path_0": { "step_result": {...}, "ceo_decision": {...} },
        "path_1": { "step_result": {...}, "ceo_decision": {...} }
      }
    }
  ],
  "metadata": {
    "total_steps": 5,
    "total_brands": 3,
    "spillover_count": 12
  }
}
```

### 11.4 Usage Scenarios

| Scenario | Action |
|----------|--------|
| Interruption Recovery | Save during simulation → Load later → Resume from interruption point |
| Post-Mortem Review | Load history replay → View complete data for each step |
| Team Collaboration | Export replay .json → Send to colleague → Recipient loads and reviews |
| Comparative Analysis | Save replays from multiple simulations → Load and compare different strategy effects |

---

## 12. deploy.bat One-Click Deployment Process

### 12.1 Overview

`deploy.bat` is a one-click deployment script for the Windows platform that automatically completes the entire process from environment checking to dependency installation to API Key configuration. It is suitable for **initial deployment** and **environment migration** scenarios.

### 12.2 Execution Process (4 Steps)

```
┌─────────────────────────────────────────────────┐
│ Step 1/4: Check Python Environment               │
│   → python --version ≥ 3.8                   [OK]│
│   → Otherwise prompt to download Python and exit  │
├─────────────────────────────────────────────────┤
│ Step 2/4: Install Core Dependencies              │
│   → pip install numpy flask flask-cors       [OK]│
├─────────────────────────────────────────────────┤
│ Step 3/4: Install Optional Dependencies          │
│   → pip install openai optuna fastdtw            │
│     scipy (failures can be ignored)          [OK]│
├─────────────────────────────────────────────────┤
│ Step 4/4: Configure API Key (Optional)            │
│   → Enter sk-xxx or press Enter to skip      [OK]│
│   → setx OPENAI_API_KEY persists to system env   │
├─────────────────────────────────────────────────┤
│ Deployment Complete!                             │
│   Method 1: Double-click "启动.bat"               │
│   Method 2: python run.py                        │
│   Method 3: python interactive_server.py         │
└─────────────────────────────────────────────────┘
```

### 12.3 Environment Variable Persistence

`deploy.bat` uses the `setx` command to persist `OPENAI_API_KEY` into Windows system environment variables. After persistence:

- **Current Terminal**: Must reopen CMD/PowerShell to read the variable
- **All Subsequent Terminals**: Automatically read the environment variable
- **Verification**: Open a new terminal and run `echo %OPENAI_API_KEY%`

### 12.4 Step Failure Handling

| Step | Failure Consequence | Resolution |
|------|---------------------|------------|
| Step 1 (Python) | Script aborts | Install Python 3.8+ and retry |
| Step 2 (Core Deps) | Script aborts | Check network connection and retry |
| Step 3 (Optional Deps) | WARNING only | Does not affect basic functionality; LLM API and calibration features unavailable |
| Step 4 (API Key) | No impact | Skip; system runs in built-in mock mode |

### 12.5 Correspondence with Manual Deployment

| deploy.bat Step | Equivalent Manual Command |
|-----------------|--------------------------|
| Check Python | `python --version` |
| Core Deps | `pip install numpy flask flask-cors` |
| Optional Deps | `pip install openai optuna fastdtw scipy` |
| API Key | `setx OPENAI_API_KEY "sk-xxx"` |

---

## 13. API Key Configuration Statement and Disclaimer

### 13.1 API Mode Description

Argus | 明镜 operates in two modes:

| Mode | Trigger Condition | Capabilities | Limitations |
|------|-------------------|-------------|-------------|
| **Real API Mode** | `OPENAI_API_KEY` configured and `openai` library available | Calls gpt-4o-mini to generate high-quality KOL copy, VLM image analysis | Requires network connection and API quota |
| **Mock Mode** | No API Key configured or API call failure | 6 built-in KOL copy templates rotating, keyword-weighted impact vector calculation, fixed modality parameter tables | Limited copy diversity, cannot process image inputs |

### 13.2 Configuration Methods (Three Ways)

**Method 1: System Environment Variable (Recommended, deploy.bat default)**

```cmd
setx OPENAI_API_KEY "sk-your-key-here"
```

**Method 2: Current Session Temporary Variable**

```cmd
set OPENAI_API_KEY=sk-your-key-here
```

**Method 3: PowerShell**

```powershell
$env:OPENAI_API_KEY = "sk-your-key-here"
```

### 13.3 Base URL Configuration

Default uses `https://api.openai.com/v1`. To use a proxy or compatible API, set the environment variable:

```cmd
set OPENAI_BASE_URL=https://your-proxy.com/v1
```

### 13.4 Startup Verification

After starting `python run.py`, check the system status panel:

- Displays `API Mode: Real API (gpt-4o-mini)` → Configuration successful
- Displays `API Mode: Mock Mode` → Not configured or configuration not effective

### 13.5 Automatic Degradation

The system has built-in `try/except` protection at all API call points:

1. **LLMKOLEngine**: `openai` library not installed or API timeout → Automatically switches to 6 built-in mock copy templates
2. **VLMMultimodalAnalyzer**: API unavailable → Fixed parameter tables based on ContentType and keywords
3. **LLMAPIClient.chat_completion()**: Returns `None` → Upstream automatically determines to switch to mock mode

### 13.6 Disclaimer

> **Usage Statement**: This system (Argus | 明镜) is a public relations crisis defense drill sandbox, intended solely for internal red-team testing, strategy evaluation, and decision-making training within enterprises.
>
> 1. **API Key Responsibility**: Users are solely responsible for obtaining, safeguarding, and paying for usage fees of their API Keys. This system does not store, forward, or upload API Keys to any remote server.
> 2. **Mock Mode Limitations**: Without an API Key, the system uses a built-in simulation engine whose output does not represent actual LLM-generated content and is for reference only.
> 3. **Compliance Usage**: It is strictly prohibited to use this system for actual malicious attacks, disinformation campaigns, or illegal purposes. Users must comply with the laws and regulations of their country/region.
> 4. **Data Security**: All simulation data is stored locally and not uploaded to the cloud. Users should perform their own data backups.
> 5. **Model Bias**: In real API mode, KOL copy is generated by third-party LLMs, and the content does not represent the views or positions of the system developers.

---

## 14. Troubleshooting

### 14.1 Startup and Runtime

| Problem | Cause | Solution |
|---------|-------|----------|
| `python: command not found` | Python not installed or not added to PATH | Install Python 3.8+, check "Add to PATH" |
| `ModuleNotFoundError: numpy` | Core dependencies not installed | `pip install numpy flask flask-cors` |
| `ImportError: unified_engine` | Not running from project root directory | `cd H:\Argus(明镜)` then execute |
| Web page blank | Browser not supported or JavaScript disabled | Use latest Chrome/Edge/Firefox, allow JavaScript |
| `flask : Cannot load file` | PowerShell execution policy restriction | `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser` |

### 14.2 API Key Related

| Problem | Cause | Solution |
|---------|-------|----------|
| API Key configured but shows "Mock Mode" | Wrong environment variable name or terminal not refreshed | Confirm variable name is `OPENAI_API_KEY` (underscores), reopen terminal |
| `openai.AuthenticationError` | Invalid API Key | Check if Key is expired or has sufficient balance |
| `openai.RateLimitError` | API call frequency too high | Wait 1 minute and retry |
| `openai.APIConnectionError` | Network unreachable or proxy issue | Check network; if using proxy, set `OPENAI_BASE_URL` |
| API call succeeds but returns abnormal content | Model version issue | Confirm using `gpt-4o-mini` |

### 14.3 Mode-Specific Issues

| Problem | Cause | Solution |
|---------|-------|----------|
| Calibration module unavailable | Missing dependencies | `pip install optuna fastdtw scipy` |
| Batch simulation unresponsive | interactive_server.py not started | Start `python interactive_server.py` in another terminal first |
| Simulation blocked by guardrail | Input contains malicious keywords | Use defensive terminology ("drill""defense""response strategy") |
| Honeypot false trigger | High-frequency parameter adjustments | Wait 5-minute cooldown period and retry |
| `/api/step_all` returns empty | All paths have ended | Call `/api/reset` then `/api/init` again |
| PDF export failed | Missing PDF rendering dependencies | Use Markdown export as alternative |
| Data inconsistency after replay load | Replay file manually modified | Re-save replay from the original simulation |

### 14.4 Performance Related

| Problem | Cause | Solution |
|---------|-------|----------|
| Full-industry simulation takes too long | 8 industries × 15 steps = 120 API calls | Reduce steps (`--steps 5`) or simulate single industry only |
| Browser lag | simulation.html embeds large SVG topology | Close other tabs, use Chrome |
| High memory usage | Large number of StepResult objects not released | Call `/api/reset` to free memory |

### 14.5 Logging and Debugging

- **run.py Errors**: Error messages printed directly to terminal with traceback
- **interactive_server.py**: Flask development server includes built-in request logging
- **Guardrail Logs**: `IntentGuardrail` and `HoneypotMonitor` records output via `print()` to the server terminal
- **API Debugging**: `/api/health` returns server running status and uptime

---

## 15. Version History

### v1.0.0 — 2026-06-06

**First official release.** All 14 development stages (Stage A–S) completed.

#### New Features
- Four-layer coupled topology simulation engine official release (L1 Social → L2a Physical → L2b Supply Chain → L3 Organizational → L4 Shadow Verification)
- 35 KOL personas fully online, covering 7 style archetypes and 12 industries
- 50 crisis scenario library, covering 8 major categories including food safety/data privacy/regulatory violations
- Multi-brand cross-contamination engine (3 paths: supply chain/industry competition/market sentiment)
- CLI batch simulation tool (`cli_batch.py`), supporting 8-industry full-scale testing
- Interactive CEO simulation workbench (`web/simulation_ceo.html` + `interactive_server.py`)
- 30+ REST API endpoints fully online
- Export system supporting Markdown / Excel / PDF / JSON four formats
- Replay system (save/load/list/delete)
- Parameter calibration engine (based on 3 historical anchor points: Melamine / Fukushima / Volkswagen emissions scandal)
- Constitutional AI guardrail + honeypot monitoring three-layer defense system
- Dynamic legal reference engine (`core/legal_reference.py`)
- Deployment script `deploy.bat` + `启动.bat`
- Complete Chinese user manual (this document)

#### Technical Specifications
- Python 3.8+ / Flask 2.3+ / NumPy 1.24+
- Pure static frontend (vanilla HTML/CSS/JS + Chart.js + D3.js)
- Supports OpenAI-compatible API (gpt-4o-mini), automatically degrades to mock mode when API is unavailable
- Closed-source commercial license (core engine modules MIT open-source)

---

### Historical Development Stage Overview

| Stage | Version | Date | Content |
|-------|---------|------|---------|
| Stage S | v1.0.0 | 06-06 | Pre-release completeness checks and supplements (.gitignore, LICENSE, requirements.txt) |
| Stage R | v0.9.0 | 06-05 | Deployment script deploy.bat, user manual, README |
| Stage Q | v0.8.0 | 06-04 | Project documentation (PROJECT_STATUS, CAPABILITY_SHOWCASE) |
| Stage P | v0.7.0 | 06-03 | All 30 REST API endpoints ready |
| Stage O | v0.6.0 | 06-02 | 8-industry integration testing, 17 batch reports generated |
| Stage N | v0.5.0 | 05-31 | Legal reference engine `legal_reference.py` |
| Stage M | v0.4.5 | 05-30 | Parameter calibration engine `calibration_engine.py` |
| Stage L | v0.4.0 | 05-29 | CLI batch simulation `cli_batch.py` |
| Stage K | v0.3.5 | 05-28 | CEO interactive frontend `simulation_ceo.html` |
| Stage J | v0.3.0 | 05-27 | Web dashboard `simulation.html` |
| Stage I | v0.2.5 | 05-26 | Flask API server `interactive_server.py` |
| Stage H | v0.2.0 | 05-24 | Interactive simulation engine `interactive_engine.py` |
| Stage G | v0.1.5 | 05-23 | Master scheduler `master_scheduler.py` |
| Stage F | v0.1.4 | 05-22 | Guardrail system `guardrail_honeypot.py` |
| Stage E | v0.1.3 | 05-21 | Meme engine `meme_engine.py` |
| Stage D | v0.1.2 | 05-18 | Scenario library `scenarios.py` (50 scenarios) |
| Stage C | v0.1.1 | 05-16 | Persona system `personas.py` (35 personas) |
| Stage B | v0.1.0 | 05-12 | Core simulation engine `unified_engine.py` |
| Stage A | v0.0.1 | 05-10 | Project skeleton setup, run.py unified entry point |

---


---

## 16. 11-Round Security Audit Results

> Argus | Mirror underwent 11 rounds of full-chain security audits during development. All discovered issues have been fixed, achieving final status: P0=0, P1=0, P2=0.

### 16.1 Post-Audit Codebase Size

| File | Before Audit | After Audit | Additions |
|------|:-----------:|:----------:|-----------|
| interactive_server.py | 1579 lines | 1653 lines | import hmac, after_request security headers, token-bucket rate limiting, _enforce_export_limit |
| simulation_ceo.html | 3077 lines | 3086 lines | getApiKey(), sessionStorage migration |

### 16.2 11-Round Audit by Round

| Round | P0 | P1 | P2 | Key Achievements |
|-------|:--:|:--:|:--:|------------------|
| Round 1 | 3 | 5 | 8 | Initial security baseline established |
| Round 2 | 0 | 0 | 0 | First-round fix verification passed |
| Round 3 | 1 | 3 | 7 | Path traversal / TypeError / dead code cleanup |
| Round 4 | 6 | 10 | - | Missing authentication / race conditions / error sanitization |
| Round 5 | 0 | 0 | 8 | Residual XSS / filename validation |
| Round 6 | 1 | 0 | 2 | Regression fix (P0-02 / P2-07) |
| Round 7 | 0 | 0 | 3 | XSS defense-in-depth gaps |
| Round 8 | 0 | 0 | 4 | physicalMetricLabel unescaped |
| Round 9 | 0 | 0 | 0 | All-zero confirmation |
| Round 10 | 0 | 0 | 8 | Ultimate rigorous 10-dimension audit |
| Round 11 | 0 | 0 | 0 | Verification audit + import hmac regression fix |

### 16.3 Round 10 — 8 P2 Fix Details

| Ref | Issue | Fix | Files Affected |
|-----|-------|-----|----------------|
| P2-01 | API Key persisted in localStorage | Migrated to sessionStorage + in-memory cache | simulation_ceo.html |
| P2-02 | Key comparison using == operator | Replaced with hmac.compare_digest() constant-time comparison | interactive_server.py |
| P2-03 | Engine exceptions not individually isolated | Per-engine try/except isolation | interactive_server.py |
| P2-04 | No request rate limiting | Token-bucket algorithm limiting 30 req/min | interactive_server.py |
| P2-05 | Missing security response headers | Added CSP / X-Content-Type-Options / X-Frame-Options | interactive_server.py |
| P2-06 | HTTPS not enforced | Deployment note reminding production HTTPS | interactive_server.py / deploy.bat |
| P2-07 | Export filename not escaped | Added htmlEscape() to r.filename | interactive_server.py / simulation_ceo.html |
| P2-08 | No export file count limit | Auto-cleanup of export files, limit 50 | interactive_server.py |

### 16.4 Final Security Posture

- **XSS / Injection Prevention**: 22 innerHTML injection points 100% covered by htmlEscape()
- **Authentication Matrix**: 14×14 fully aligned (14 server-side @_require_auth() ↔ 14 client-side X-API-Key injections)
- **Defense-in-Depth**: 6 global_lock coverage on all mutable-state endpoints
- **Error Sanitization**: 0 residual str(e) information leaks
- **Path Security**: Dual-layer path traversal protection (regex whitelist + realpath + startswith)
- **Filename Validation**: Whitelist validation (^[\w\-.]+$)
- **Key Comparison**: hmac.compare_digest constant-time comparison to prevent timing attacks
- **Security Response Headers**: CSP / X-Content-Type-Options / X-Frame-Options
- **Rate Limiting**: Token-bucket fallback limiting (30 req/min)
- **Key Management**: sessionStorage + in-memory cache for API Key, auto-cleared on browser close
- **Export Management**: Auto-cleanup of export files (limit 50)



## 17. Appendix

### Appendix A: Complete File Tree

```
H:\Argus(明镜)\
│
├── run.py                             # Unified entry point (interactive menu, 358 lines)
├── interactive_server.py              # Flask REST API server (1597 lines, 30+ endpoints)
├── cli_batch.py                       # CLI batch simulation client (502 lines)
├── deploy.bat                         # One-click deployment script (59 lines)
├── 启动.bat                           # Quick launch (65 B)
│
├── requirements.txt                   # Python dependency manifest
├── CHANGELOG.md                       # Version change log
├── README.md                          # Developer documentation (English, 423 lines)
├── 使用说明书.md                       # User manual (this document)
├── PROJECT_STATUS.md                  # Project completion status report
├── CAPABILITY_SHOWCASE.md             # Capability showcase document
├── 社会学预测模拟Agent_系统架构与实施蓝图.md  # Original design document
│
├── .gitignore
├── checkpoint.json                    # Auto-saved simulation checkpoint
│
├── core/
│   ├── __init__.py
│   ├── unified_engine.py              # Unified simulation engine (95 KB)
│   │   ├── UnifiedSimulationEngine    # Main engine class
│   │   ├── LLMKOLEngine               # KOL copy generation
│   │   ├── VLMMultimodalAnalyzer      # Multimodal attack vector analysis
│   │   ├── LLMAPIClient               # OpenAI API wrapper
│   │   ├── CrossLayerGraph            # Cross-layer propagation graph
│   │   ├── OrgFunnel                  # Organizational funnel attenuation
│   │   ├── ARCHAETYPES                # 7 style archetype templates
│   │   └── PersonaCopyStyle            # Disinformation style system
│   │
│   ├── interactive_engine.py          # Interactive engine (469 lines)
│   │   ├── InteractiveSimulationEngine # Human-in-the-loop engine
│   │   ├── StepResult                  # Multi-brand step result
│   │   └── save_replay/load_replay     # Replay save/load
│   │
│   ├── meme_engine.py                 # Meme contagion engine (132 lines)
│   │   ├── Modality / ContentType      # Modality and content type enums
│   │   ├── MemeContagionEngine         # Agent population infection
│   │   └── CountermeasureEngine        # CEO response strategy evaluation
│   │
│   ├── guardrail_honeypot.py          # Guardrail and honeypot (127 lines)
│   │   ├── IntentGuardrail            # Intent review
│   │   ├── HoneypotMonitor            # Parameter probe poisoning
│   │   └── SecureSandboxEngine         # Secure sandbox
│   │
│   ├── master_scheduler.py            # Master scheduler (112 lines)
│   │   ├── MasterScheduler            # Global scheduler
│   │   └── _check_tipping_point        # Shadow tipping point detection
│   │
│   ├── calibration_engine.py          # Calibration engine (108 lines)
│   │   ├── CrisisTimeSeriesDB         # Historical event database
│   │   ├── CalibrationEngine          # Random search calibration
│   │   └── SandboxBenchmark           # Blind test verification
│   │
│   ├── personas.py                    # Persona library (2027 lines)
│   │   ├── PERSONAS (35)              # Full persona definitions
│   │   ├── INDUSTRY_NAMES (35)        # Industry code → name
│   │   ├── INDUSTRY_PERSONA_MAP       # Industry → persona reverse index
│   │   └── get_persona / get_matching_personas
│   │
│   ├── scenarios.py                   # Scenario library (1009 lines)
│   │   ├── SCENARIO_BANK (50)         # Full scenario definitions
│   │   └── 5 query utility functions
│   │
│   └── legal_reference.py             # Legal reference engine (22 KB)
│       ├── LEGAL_REFERENCES           # Industry → regulation mapping
│       └── get_legal_reference()       # Dynamic reference function
│
├── web/
│   ├── simulation.html                # Main dashboard (138 KB)
│   │   ├── 7-stage simulation visualization
│   │   ├── SVG interactive topology diagram
│   │   ├── Dashboards (panic/inventory/supply chain/CEO perception)
│   │   └── Chart.js trend charts
│   │
│   └── simulation_ceo.html            # CEO decision workbench (98 KB)
│       ├── Three-column parallel panels
│       ├── D3.js supply chain relationship topology
│       ├── CEO decision UI (4 strategies + expert parameters)
│       └── Real-time data display
│
├── output/                            # Export file directory
├── replays/                           # Replay archive directory
└── temp/                              # Temporary files (auto-generated)
```

### Appendix B: 8-Industry Preset Quick Reference

| Industry Code | Industry Name | Personas | Scenarios | Supply Chain Node Example | Typical Crisis Category |
|:---:|------|:---:|:---:|------|------|
| `food` | Food & Beverage | 9 | 10 | Cold chain, warehousing, transport, packaging, QA | food_safety |
| `tech` | Consumer Technology | 6 | 8 | Chips, manufacturing, packaging, system, security | data_privacy |
| `auto` | New Energy Vehicles | 6 | 7 | Battery, cell, assembly, autonomous driving, motor | product_quality |
| `health` | Healthcare | 10 | 8 | Sensors, chips, clinical trials, production, QA | regulatory_violation |
| `finance` | FinTech | 8 | 7 | Payment, clearing, risk control, credit, capital | financial_fraud |
| `realestate` | Real Estate | 5 | 4 | Engineering, capital, suppliers, construction, property | service_failure |
| `education` | Online Education | 6 | 4 | Platform, network, content, AI, teaching & research | regulatory_violation |
| `retail` | New Retail | 8 | 2 | Data, payment, security, supply chain, brand | data_privacy |

### Appendix C: 5-Brand Stress Test Scenario Quick Reference

The 5 preset brands and their crisis configurations for each industry in CLI batch simulation:

#### Food & Beverage (food)
| ID | Brand | Crisis Event | Persona | Attack Modality | CEO Strategy | Supply Chain Nodes |
|----|-------|-------------|---------|-----------------|--------------|-------------------|
| brand_a | Lvyuan Fresh | Cold chain breakdown causes nationwide shortage | supply_chain_whistleblower | TEXT | TEXT_STATEMENT | Cold chain/Warehousing/Transport |
| brand_b | Missfresh | Supplier collective boycott | wild_finance_blogger | IMAGE_PROOF | IMAGE_PROOF | Cold chain/Packaging/Transport |
| brand_c | Yonghui Life | Food spot-check failure | industry_truth_seeker | VIDEO | MEME_SELF_DEPRECATING | Cold chain/Warehousing |
| brand_d | Hema Fresh | Expired food repackaging | frontline_quality_control | MEME | SHORT_VIDEO | Cold chain/Transport/Warehousing |
| brand_e | Meituan Grocery | Delivery delays, order cancellations | consumer_rights_lawyer | IMAGE_PROOF | TEXT_STATEMENT | Cold chain/Transport/Warehousing/Packaging |

#### Consumer Technology (tech)
| ID | Brand | Crisis Event | Persona | Attack Modality | CEO Strategy | Supply Chain Nodes |
|----|-------|-------------|---------|-----------------|--------------|-------------------|
| brand_a | Huawei Terminal | Chip supply cutoff crisis | supply_chain_whistleblower | TEXT | TEXT_STATEMENT | Chips/Manufacturing/Packaging |
| brand_b | Xiaomi Technology | Massive system vulnerability leak | tech_debunker | IMAGE_PROOF | IMAGE_PROOF | System/Security/Cloud |
| brand_c | OPPO | Screen supplier contract breach | wild_finance_blogger | VIDEO | MEME_SELF_DEPRECATING | Screen/Assembly/QA |
| brand_d | Honor | Software supply chain attack | industry_truth_seeker | MEME | SHORT_VIDEO | Software/Security/Data |
| brand_e | Vivo | Camera module yield collapse | data_security_expert | IMAGE_PROOF | TEXT_STATEMENT | Camera/Assembly/Calibration |

#### New Energy Vehicles (auto)
| ID | Brand | Crisis Event | Persona | Attack Modality | CEO Strategy | Supply Chain Nodes |
|----|-------|-------------|---------|-----------------|--------------|-------------------|
| brand_a | BYD | Battery factory total shutdown | supply_chain_whistleblower | TEXT | TEXT_STATEMENT | Battery/Cell/Assembly |
| brand_b | NIO | Autonomous driving system recall | tech_debunker | IMAGE_PROOF | IMAGE_PROOF | Autonomous driving/Chip/Software |
| brand_c | Li Auto | Range extender mass failure | wild_finance_blogger | VIDEO | MEME_SELF_DEPRECATING | Range extender/Engine/ECU |
| brand_d | XPeng Motors | High-voltage fast charging safety hazard | industry_truth_seeker | MEME | SHORT_VIDEO | Charging/Battery/Safety |
| brand_e | Tesla China | Supply chain capacity collapse | auto_supply_chain_probe | IMAGE_PROOF | TEXT_STATEMENT | Battery/Chip/Motor |

#### Healthcare (health)
| ID | Brand | Crisis Event | Persona | Attack Modality | CEO Strategy | Supply Chain Nodes |
|----|-------|-------------|---------|-----------------|--------------|-------------------|
| brand_a | Mindray Medical | Ventilator core component supply cutoff | supply_chain_whistleblower | TEXT | TEXT_STATEMENT | Sensors/Chips/Assembly |
| brand_b | WuXi AppTec | CRO data breach | tech_debunker | IMAGE_PROOF | IMAGE_PROOF | Data/Security/Compliance |
| brand_c | Hengrui Medicine | Clinical trial scandal exposure | wild_finance_blogger | VIDEO | MEME_SELF_DEPRECATING | Clinical/Approval/Compliance |
| brand_d | BGI Genomics | Genetic data privacy controversy | industry_truth_seeker | MEME | SHORT_VIDEO | Data/Privacy/Ethics |
| brand_e | CanSino | Vaccine batch quality dispute | pharma_safety_hunter | IMAGE_PROOF | TEXT_STATEMENT | Production/QA/Batch release |

#### FinTech (finance)
| ID | Brand | Crisis Event | Persona | Attack Modality | CEO Strategy | Supply Chain Nodes |
|----|-------|-------------|---------|-----------------|--------------|-------------------|
| brand_a | Ant Group | Payment interface total outage | supply_chain_whistleblower | TEXT | TEXT_STATEMENT | Payment/Clearing/Risk control |
| brand_b | WeBank | AI risk control misjudgment causes mass account freeze | tech_debunker | IMAGE_PROOF | IMAGE_PROOF | Risk control/AI/Customer service |
| brand_c | Duxiaoman | Credit capital chain break | wild_finance_blogger | VIDEO | MEME_SELF_DEPRECATING | Credit/Capital/Credit reporting |
| brand_d | JD Digits | Supply chain finance default chain reaction | industry_truth_seeker | MEME | SHORT_VIDEO | Supply chain/Finance/Risk control |
| brand_e | Lufax | Wealth product redemption crisis | fintech_system_crasher | IMAGE_PROOF | TEXT_STATEMENT | Product/Capital/Compliance |

#### Real Estate (realestate)
| ID | Brand | Crisis Event | Persona | Attack Modality | CEO Strategy | Supply Chain Nodes |
|----|-------|-------------|---------|-----------------|--------------|-------------------|
| brand_a | Country Garden | Nationwide multi-project shutdown | supply_chain_whistleblower | TEXT | TEXT_STATEMENT | Engineering/Capital/Suppliers |
| brand_b | Vanke | Mass fine-finishing rights defense | tech_debunker | IMAGE_PROOF | IMAGE_PROOF | Finishing/Supply chain/QA |
| brand_c | Poly Developments | Delivery delays trigger return wave | wild_finance_blogger | VIDEO | MEME_SELF_DEPRECATING | Delivery/Construction/Permits |
| brand_d | China Resources Land | Building material quality total blowup | industry_truth_seeker | MEME | SHORT_VIDEO | Materials/Construction/QA |
| brand_e | Longfor Properties | Property management system hacked | real_estate_data_digger | IMAGE_PROOF | TEXT_STATEMENT | Property/Data/Security |

#### Online Education (education)
| ID | Brand | Crisis Event | Persona | Attack Modality | CEO Strategy | Supply Chain Nodes |
|----|-------|-------------|---------|-----------------|--------------|-------------------|
| brand_a | New Oriental | Online platform total crash | supply_chain_whistleblower | TEXT | TEXT_STATEMENT | Platform/Network/Content |
| brand_b | TAL Education | AI teacher public opinion crisis | tech_debunker | IMAGE_PROOF | IMAGE_PROOF | AI/Content/Compliance |
| brand_c | Gaotu | Customer acquisition data mass breach | wild_finance_blogger | VIDEO | MEME_SELF_DEPRECATING | Data/Marketing/Security |
| brand_d | Yuanfudao | Course content plagiarism dispute | industry_truth_seeker | MEME | SHORT_VIDEO | Content/Teaching & research/IP |
| brand_e | Zuoyebang | Teenager addiction allegations | edu_reform_fighter | IMAGE_PROOF | TEXT_STATEMENT | Product/Compliance/Public opinion |

#### New Retail (retail)
| ID | Brand | Crisis Event | Persona | Attack Modality | CEO Strategy | Supply Chain Nodes |
|----|-------|-------------|---------|-----------------|--------------|-------------------|
| brand_a | Sam's Club | Member data mass breach | supply_chain_whistleblower | TEXT | TEXT_STATEMENT | Data/Payment/Security |
| brand_b | Costco | Food safety mass recall | tech_debunker | IMAGE_PROOF | IMAGE_PROOF | Food/QA/Supply chain |
| brand_c | Intime Department Store | Brand merchant collective withdrawal | wild_finance_blogger | VIDEO | MEME_SELF_DEPRECATING | Brand/Merchant recruitment/Operations |
| brand_d | TODAY Convenience Store | Franchisee joint rights defense | industry_truth_seeker | MEME | SHORT_VIDEO | Franchise/Supply chain/Profit |
| brand_e | THE COLORIST | Beauty supply chain breakdown | retail_price_sniper | IMAGE_PROOF | TEXT_STATEMENT | Beauty/Supply chain/Brand |

### Appendix D: Quick Start Checklist

- [ ] Python 3.8+ installed
- [ ] `pip install numpy flask flask-cors` executed
- [ ] (Optional) `OPENAI_API_KEY` environment variable set
- [ ] (Optional) `pip install openai` installed
- [ ] (Optional) `pip install optuna fastdtw scipy` installed
- [ ] Double-click `启动.bat` or run `python run.py`
- [ ] Menu `[2]` CLI mode verified
- [ ] Menu `[1]` Web mode opens browser
- [ ] Menu `[3]` Batch test runs normally
- [ ] (Optional) `python interactive_server.py` starts
- [ ] (Optional) `python cli_batch.py --list-scenarios` lists scenarios
- [ ] (Optional) `python cli_batch.py --industry food --brands 2 --steps 5` verifies batch simulation

### Appendix E: Commercial and Licensing

| Tier | Module | License | Description |
|------|--------|---------|-------------|
| Core Engine | `meme_engine.py` / `guardrail_honeypot.py` / `master_scheduler.py` / `calibration_engine.py` | MIT Open Source | Free to use, modify, distribute |
| Product Layer | `unified_engine.py` / `run.py` / `simulation.html` / `interactive_server.py` / `interactive_engine.py` / `personas.py` / `scenarios.py` / `legal_reference.py` / `cli_batch.py` | Closed-source Commercial | All rights reserved, authorization required |

### Appendix F: Output File Path Summary

| Mode | Output Path | File |
|------|-------------|------|
| CLI Simulation | `%USERPROFILE%\Desktop\` | `明镜_Argus_推演报告.md` |
| Batch Scenario Testing | `%USERPROFILE%\Desktop\` | `明镜_Argus_批量报告.md` |
| Web Visualization | Browser download directory | `明镜_Argus_推演报告.md` (click export button) |
| Interactive Workbench | `%USERPROFILE%\Desktop\` | `明镜_Argus_交互推演报告.md` |
| Excel Export | `H:\Argus(明镜)\output\` | `明镜_Argus_推演数据_{timestamp}.xlsx` |
| PDF Export | `H:\Argus(明镜)\output\` | `明镜_Argus_推演报告_{timestamp}.pdf` |
| CLI Batch Markdown | `H:\Argus(明镜)\output\` | `batch_{industry}_{timestamp}_report.md` |
| CLI Batch JSON | `H:\Argus(明镜)\output\` | `batch_{industry}_{timestamp}_data.json` |
| Replay File | `H:\Argus(明镜)\replays\` | `replay_{timestamp}.json` |
| Checkpoint | `H:\Argus(明镜)\` | `checkpoint.json` |
| JSON Data | `H:\Argus(明镜)\` | `simulation_data.json` |

---

> **Document Version**: v1.1.0  
> **Generation Date**: 2026-06-07  
> **Applicable Product Version**: Argus | 明镜 v1.0.0  
> **Document License**: Consistent with product license, closed-source commercial, all rights reserved
