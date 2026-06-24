# Argus (明镜) — System Architecture & Data Flow View

> **Version**: v1.0.0 | **Date**: 2026-06-07 | **File Inventory**: 16 core modules · 7,614 lines Python · 5,095 lines HTML · 30 API endpoints

---

## 1. Overall Topology: Four-Layer Coupling

```
┌─────────────────────────────────────────────────────────────────────┐
│                      L1  Social Cognition Layer                      │
│                                                                     │
│  ┌─────────────────┐   ┌─────────────────────┐                      │
│  │ LLMKOLEngine    │──▶│ MemeContagionEngine │                      │
│  │ KOL Attack Copy │   │ Agent Herd Contagion│                      │
│  │ Generation      │   │ (200+ Personas)     │                      │
│  └─────────────────┘   └──────────┬──────────┘                      │
│                                   │ panic ∈ [0,1]                  │
│                                   │                                │
│                    P_panic × 1.2 ─│─▶ offline_shock                 │
│                                   │                                │
├───────────────────────────────────┼────────────────────────────────┤
│                    L2a  Offline Physical Layer                      │
│                                   ▼                                │
│              inventory -= offline_shock × 0.3                       │
│              │                                                      │
│              │  inventory < 0.20                                    │
│              ▼                                                      │
├─────────────────────────────────────────────────────────────────────┤
│                     L2b  Supply Chain Layer                          │
│                                                                     │
│  ┌──────────────────────────────┐   ┌────────────────────────────┐  │
│  │ Disruption Determination     │──▶│ CrossInfectionEngine       │  │
│  │ Panic Backlash L1 (+0.2)     │   │ Cross-Brand Chain Infection│  │
│  │                              │   │ via Shared Supply Chain    │  │
│  └──────────────────────────────┘   └────────────┬───────────────┘  │
│                                                   │                 │
│              Real Pressure × 0.35 ────────────────│──▶ CEO Perception│
│                                                   │                 │
├───────────────────────────────────────────────────┼─────────────────┤
│                 L3  Organizational Cognition Layer │                 │
│                                                   ▼                 │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │ OrgFunnel — Organizational Funnel Attenuation                 │   │
│  │  ground_truth_pressure → perceived_pressure (0.35×)           │   │
│  │  → CEO Systemic Blindness → Wrong Decisions → Deterioration   │   │
│  └──────────────────────────────────────────────────────────────┘   │
│                                                                     │
├─────────────────────────────────────────────────────────────────────┤
│               L4  Shadow Verification Layer (Independent)            │
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │ MasterScheduler                                                │   │
│  │  · Not affected by OrgFunnel attenuation                       │   │
│  │  · Independent threshold detection (panic > 0.8 AND            │   │
│  │    inventory < 0.25)                                           │   │
│  │  · Shadow report produced in parallel with L3 perceived report │   │
│  └──────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────┘
```

### Cross-Layer Conduction Coefficients Overview

| Conduction Relationship | Direction | Formula / Coefficient | Location |
|--------------------------|-----------|----------------------|----------|
| L1 → L2a | Social Panic → Offline Foot Traffic | `shock = panic × 1.2` | `CrossLayerGraph.update_external()` |
| L2a → L2b | Inventory → Disruption | Triggered by `inventory < 0.20` | `CrossLayerGraph.propagate()` |
| L2b → L1 | Disruption → Panic Backlash | `panic += 0.2` | `CrossLayerGraph.propagate()` |
| L2b → L3 | Real Pressure → CEO Perception | `perceived = real × 0.35` | `OrgFunnel.process()` |
| Cross-Brand Spillover | Media Competition Damping | `max(0.3, 1.0 − 0.08 × (n−2))` | `social_to_physical()` |

---

## 2. Module Architecture Overview

```
                      User Entry
                           │
          run.py ─────────┼────────── cli_batch.py
     (Interactive Menu)   │         (Batch Simulation)
                           │
              ┌────────────┴────────────┐
              │                         │
    ┌─────────▼──────────┐   ┌─────────▼──────────┐
    │ interactive_server │   │ Web Server (Flask) │
    │  (30 API + CEO)    │   │ simulation.html    │
    └─────────┬──────────┘   └─────────┬──────────┘
              │                         │
              └────────────┬────────────┘
                           │
              ┌────────────▼────────────┐
              │  UnifiedSimulationEngine │  ◀── Main Engine (97KB)
              └────────────┬────────────┘
                           │
      ┌────────────────────┼────────────────────┐
      │                    │                    │
┌─────▼─────┐    ┌────────▼────────┐   ┌───────▼───────┐
│ Scenarios │    │   Personas      │   │   Phases      │
│ (50 Scen.)│    │(200+ Agent Pers)│   │  1 → 2 → ... │
└───────────┘    └─────────────────┘   └───────┬───────┘
                                               │
      ┌────────────────────────────────────────┼────────────────────────────────────┐
      │                                        │                                    │
┌─────▼─────────┐  ┌───────────────┐  ┌────────▼───────┐  ┌───────────────┐  ┌──────▼────────┐
│ LLMKOLEngine  │  │MemeContagion  │  │ CrossLayerGraph │  │ Countermeasure │  │ MasterScheduler│
│ KOL Copy Gen  │  │ Contagion Math│  │ 4-Layer Cond.   │  │ CEO Response   │  │ Independent    │
│               │  │ Model         │  │ DAG             │  │ Evaluation     │  │ Verification   │
└───────┬───────┘  └───────┬───────┘  └────────┬───────┘  └───────┬───────┘  └───────┬───────┘
        │                  │                    │                  │                  │
        │          ┌───────┴───────┐   ┌────────┴───────┐   ┌─────┴─────┐   ┌────────┴───────┐
        │          │ VLMMultimodal │   │  OrgFunnel     │   │ Guardrail │   │ Calibration     │
        │          │ Multimodal    │   │  Org Cognition │   │ Honeypot  │   │ Param. Calib.   │
        │          │ Analysis      │   │  Attenuation   │   │           │   │ Sandbox         │
        │          └───────────────┘   └────────────────┘   └───────────┘   └────────────────┘
        │
        └─────────────────────────────────────────────────────────────────────┐
                                                                              │
┌─────────────────────────────────────────────────────────────────────────────▼──┐
│                            Export & Persistence Layer                            │
│                                                                                │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐        │
│  │ Markdown │  │  Excel   │  │   PDF    │  │  JSON    │  │  Replay  │        │
│  │ Report   │  │ (.xlsx)  │  │ (.pdf)   │  │ (raw)    │  │ Snapshot │        │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  └──────────┘        │
│                                                                                │
│  ┌──────────┐  ┌──────────┐                                                    │
│  │Checkpoint│  │  Health  │                                                    │
│  │ Auto-Save│  │  Monitor │                                                    │
│  └──────────┘  └──────────┘                                                    │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Module Responsibility Quick Reference

### 3.1 Entry Layer

| File | Size | Responsibility |
|------|------|----------------|
| `run.py` | 13 KB | Unified entry menu: [1] Web Viz [2] CLI [3] Interactive [4] Calibration |
| `interactive_server.py` | 62 KB | Flask HTTP server, 30 API endpoints, static file hosting |
| `cli_batch.py` | 21 KB | Batch simulation engine, 8 industries × up to 5 brands, JSON/MD dual output |
| `deploy.bat` | 2 KB | One-click deploy: detect Python → install dependencies → set API Key → launch |
| `启动.bat` | 0.1 KB | Quick-launch shortcut |

### 3.2 Core Engine Layer (`core/`)

| File | Size | Responsibility |
|------|------|----------------|
| `unified_engine.py` | 97 KB | **Main Engine**: 6-phase simulation loop + LLM API + Reporter + CrossLayerGraph + OrgFunnel |
| `meme_engine.py` | 5 KB | **Contagion Mathematical Model**: Agent cognitive state machine + modality transitions + infection rate formula |
| `master_scheduler.py` | 5 KB | **Shadow Verification**: Independent threshold detection, MockLLM/MockGraph/MockOrg |
| `calibration_engine.py` | 4 KB | **Parameter Calibration**: TimeSeriesDB + CalibrationEngine, based on historical anchor events |
| `guardrail_honeypot.py` | 5 KB | **Security Sandbox**: IntentGuardrail + HoneypotMonitor |
| `interactive_engine.py` | 18 KB | **CEO Interactive Engine**: Extends UnifiedEngine, pause/resume + multi-path parallel |
| `personas.py` | 121 KB | **Persona Library**: 200+ Agent personas, 4 archetypes × 8 industries, with narrative styles / modality preferences / contagion resistance |
| `scenarios.py` | 61 KB | **Scenario Library**: ~50 crisis scenario templates, with trigger events / brand config / initial parameters |
| `legal_reference.py` | 23 KB | **Legal Reference Corpus**: Compliance frameworks and China regulation index |

### 3.3 Web Frontend Layer (`web/`)

| File | Size | Responsibility |
|------|------|----------------|
| `simulation.html` | 141 KB | **Public Visualization Panel**: Four-layer real-time metrics + SVG topology + step animation + report download |
| `simulation_ceo.html` | 100 KB | **CEO Interactive Workbench**: Multi-path parallel + pause decisions + spillover network graph + brand comparison table |

### 3.4 Data Directories

| Directory | Content |
|-----------|---------|
| `output/` | Batch simulation results (JSON + Markdown) |
| `replays/` | Session replay snapshots |
| `reports/` | Generated reports |

---

## 4. Core Data Flow: Lifecycle of a Complete Simulation

```
User Action                     System Internal                  API / Output
────────                        ────────                        ────────────

POST /api/init
  │
  ├─ Scenario Loading ────▶ scenarios.py Match Template
  ├─ Persona Matching ────▶ personas.py Filter 200+ Agents
  ├─ Brand Registration ──▶ Inject into brand_registry
  └─ Init Response ───────────────────────────────────▶ 200 OK {path_count: N}

POST /api/step_all × Multiple Rounds
  │
  │  Phase 1-2: KOL Attack
  │  ┌─────────────────────────────────────────────────┐
  │  │ LLMKOLEngine.generate()                         │
  │  │   ├─ Has API Key → OpenAI Call → KOL Copy      │
  │  │   └─ No API Key → Mock Mode → 6 Built-in       │
  │  │       Template Rotations                        │
  │  └─────────────────────────────────────────────────┘
  │
  │  Phase 3: Agent Contagion
  │  ┌─────────────────────────────────────────────────┐
  │  │ MemeContagionEngine.step()                      │
  │  │   Agent State Machine: idle → curious → sharing │
  │  │                      → believer → detractor     │
  │  │   P_infect = β_base × modality_weight           │
  │  │            × content_amplify × persona_resist    │
  │  │   panic = Σ(believer + detractor) / N_agents    │
  │  └─────────────────────────────────────────────────┘
  │
  │  Phase 4: Cross-Layer Conduction
  │  ┌─────────────────────────────────────────────────┐
  │  │ CrossLayerGraph.propagate()                     │
  │  │   L1→L2a: offline_shock = panic × 1.2          │
  │  │   L2a:      inventory -= shock × 0.3            │
  │  │   L2a→L2b:  if inventory < 0.20 → disruption    │
  │  │   L2b→L1:   panic += 0.2 (Backlash)            │
  │  │   L2b→L3:   perceived = real × 0.35 (Funnel)   │
  │  └─────────────────────────────────────────────────┘
  │
  │  Phase 5: CEO Response
  │  ┌─────────────────────────────────────────────────┐
  │  │ CountermeasureEngine.evaluate(strategy)         │
  │  │   4 Strategies: TEXT_STATEMENT / IMAGE_PROOF     │
  │  │                MEME_SELF_DEPRECATING /           │
  │  │                SHORT_VIDEO                       │
  │  │   → Calculate Mitigation Factor → Adjust Panic  │
  │  │     Decay                                       │
  │  └─────────────────────────────────────────────────┘
  │
  │  Phase 6a: Multi-Brand Spillover
  │  ┌─────────────────────────────────────────────────┐
  │  │ CrossInfectionEngine between shared supply      │
  │  │   chain brands                                  │
  │  │   Competition Damping: max(0.3, 1.0 − 0.08×     │
  │  │   (n−2))                                        │
  │  │   Disruption Propagation: upstream brand        │
  │  │   disruption → downstream brand contagion       │
  │  └─────────────────────────────────────────────────┘
  │
  │  Phase 6b: Shadow Verification
  │  ┌─────────────────────────────────────────────────┐
  │  │ MasterScheduler.verify()                        │
  │  │   Independent threshold recalculation → Compare │
  │  │   with L3 → Output Deviation Report             │
  │  └─────────────────────────────────────────────────┘
  │
  └─ Auto-save every 3 steps ──────────────────▶ checkpoint.json

Final Output
  │
  ├─ Markdown Report ──────▶ /api/report
  ├─ Excel Export ─────────▶ /api/export/excel
  ├─ PDF Export ───────────▶ /api/export/pdf
  ├─ Replay Snapshot ──────▶ /api/replay/save
  └─ Batch Comparison ─────▶ output/batch_*.md
```

---

## 5. API Overview (30 Endpoints)

```
                    ┌──────────────────┐
                    │   Flask Server   │
                    │   Port :5000     │
                    └────────┬─────────┘
                             │
   ┌─────────────┬───────────┼───────────┬─────────────┬─────────────┐
   │             │           │           │             │             │
   ▼             ▼           ▼           ▼             ▼             ▼
┌──────┐   ┌──────────┐ ┌────────┐ ┌────────┐  ┌──────────┐  ┌──────────┐
│Static│   │  Init &  │ │ State &│ │Personas│  │  Export  │  │  Replay  │
│      │   │ Control  │ │ Report │ │   &    │  │          │  │          │
│      │   │          │ │        │ │Scenarios│  │          │  │          │
├──────┤   ├──────────┤ ├────────┤ ├────────┤  ├──────────┤  ├──────────┤
│GET / │   │POST init │ │GET     │ │GET     │  │POST      │  │POST save │
│GET / │   │POST step │ │ state  │ │ perso- │  │ export/  │  │POST load │
│simu- │   │POST step_│ │ /:id   │ │ nas/   │  │ excel    │  │GET  list │
│lation│   │     all  │ │GET     │ │ list   │  │POST      │  │DELETE    │
│_ceo  │   │POST      │ │ state_ │ │GET     │  │ export/  │  │ del      │
│      │   │ decide/  │ │ all    │ │ match  │  │ pdf      │  │          │
│      │   │  :id     │ │POST    │ │GET     │  │          │  │          │
│      │   │POST      │ │ report │ │dialogue│  │          │  │          │
│      │   │ decide_  │ │        │ │GET     │  │          │  │          │
│      │   │  all     │ │        │ │scena-  │  │          │  │          │
│      │   │POST reset│ │        │ │rios/   │  │          │  │          │
│      │   │          │ │        │ │list    │  │          │  │          │
│      │   │          │ │        │ │POST    │  │          │  │          │
│      │   │          │ │        │ │load    │  │          │  │          │
│      │   │          │ │        │ │GET     │  │          │  │          │
│      │   │          │ │        │ │search  │  │          │  │          │
└──────┘   └──────────┘ └────────┘ └────────┘  └──────────┘  └──────────┘

   ┌──────────┐  ┌──────────┐
   │Persistence│  │  Health  │
   │          │  │  Monitor │
   ├──────────┤  ├──────────┤
   │POST save │  │GET health│
   │GET check-│  │GET stats │
   │  point   │  │          │
   │POST      │  │          │
   │ restore  │  │          │
   └──────────┘  └──────────┘
```

### Endpoint Details

#### Static
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Public visualization panel simulation.html |
| GET | `/simulation_ceo` | CEO interactive workbench simulation_ceo.html |

#### Init & Control
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/init` | Initialize simulation (brand / persona / modality / path config) |
| POST | `/api/step/<path_id>` | Advance single path by one step |
| POST | `/api/step_all` | Advance all active paths |
| POST | `/api/decide/<path_id>` | Inject CEO decision into single path |
| POST | `/api/decide_all` | Batch inject CEO decisions |
| POST | `/api/reset` | Reset all simulation states |

#### State & Report
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/state/<path_id>` | Single path full state |
| GET | `/api/state_all` | All paths aggregated state |
| POST | `/api/report` | Generate Markdown report |

#### Personas & Scenarios
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/personas/list` | List 200+ personas (filterable) |
| POST | `/api/personas/match` | Semantic match personas to scenarios |
| POST | `/api/personas/dialogue` | Generate persona dialogue narratives |
| GET | `/api/scenarios/list` | List ~50 scenarios by industry |
| POST | `/api/scenarios/load` | Load scenario into simulation |
| GET | `/api/scenarios/search` | Keyword search scenarios |

#### Export
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/export/excel` | Export Excel (.xlsx) |
| POST | `/api/export/pdf` | Export PDF (.pdf) |

#### Replay
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/replay/save` | Save replay snapshot |
| POST | `/api/replay/load` | Load replay snapshot |
| GET | `/api/replay/list` | List all replays |
| DELETE | `/api/replay/delete` | Delete replay snapshot |

#### Persistence
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/save` | Save checkpoint (auto-called every 3 steps) |
| GET | `/api/checkpoint` | Read latest checkpoint |
| POST | `/api/restore` | Restore from specified checkpoint |

#### Health Monitor
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check (status / uptime / path count / alerts) |
| GET | `/api/stats` | Usage stats (requests / error rate / replay count) |

---

## 6. Agent Contagion Mathematical Model

### 6.1 State Machine

```
   ┌─────────────────────────────────────────────┐
   │                                             │
   ▼                                             │
 ┌──────┐    ┌─────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
 │ idle │───▶│ curious  │───▶│ sharing  │───▶│ believer │───▶│detractor │
 └──────┘    └─────────┘    └──────────┘    └──────────┘    └──────────┘
                  │                │                              │
                  └────────────────┴──────────────────────────────┘
                                    │
                                    ▼
                              ┌──────────┐
                              │ immune   │  (Recovery / Immunity)
                              └──────────┘
```

### 6.2 Infection Probability Formula

```
P_infect = β_base × modality_weight × content_amplify × persona_resist × network_effect

Where:
  β_base          = 0.15 (Base infection rate)
  modality_weight = TEXT:1.0 | IMAGE_PROOF:1.4 | VIDEO:1.6 | MEME:1.8
  content_amplify = EMOTIONAL:1.3 | RATIONAL:0.9 | INVESTIGATIVE:1.1
  persona_resist  = (1.0 − contagion_resistance)  Per-persona independent parameter
  network_effect  = 1.0 + 0.05 × infected_neighbor_count
```

### 6.3 Modality Transition Trigger Conditions

| Current Modality → Target Modality | Trigger Condition |
|-------------------------------------|-------------------|
| TEXT → IMAGE_PROOF | Auto-upgrade when panic < 0.3 after 3 steps |
| TEXT → MEME | Viral spread when panic > 0.5 |
| IMAGE_PROOF → VIDEO | Investigative narrative + panic > 0.4 |
| VIDEO → MEME | Emotional narrative + panic > 0.6 |

---

## 7. Cross-Brand Cross-Infection Engine

```
      Brand A (Food)            Brand B (Food)           Brand C (Auto)
       ┌──────────┐             ┌──────────┐             ┌──────────────┐
       │Disruption│             │  Shared  │             │Independent   │
       │ Occurs   │             │ Supplier │             │Supply Chain  │
       └────┬─────┘             └────┬─────┘             └────┬─────────┘
            │                        │                        │
            │  supply_chain_deps     │                        │
            ├───────────────────────►│                        │
            │  Infection Propagation│                        │
            │  infection =          │                        │
            │  disruption_degree    │                        │
            │  × dependency_ratio   │                        │
            │  × media_damp         │                        │
            │                       │                        │
            ▼                       ▼                        │
      panic += 0.15           panic += 0.10           (Not Affected)
```

### Infection Coefficients

| Parameter | Description | Value |
|-----------|-------------|-------|
| `dependency_ratio` | Supplier overlap degree | 0.0 ~ 1.0 (defined in config) |
| `media_damp` | Media competition damping | `max(0.3, 1.0 − 0.08 × (n−2))` |
| `disruption_degree` | Disruption severity | `1.0 − inventory_remaining` |

---

## 8. CEO Organizational Funnel Attenuation Model

```
   Real Crisis Pressure                         CEO Perceived Pressure
   ──────────────────                           ──────────────────────

    ground_truth ────┐                            ┌─── perceived
        1.0          │                            │      0.35
        0.8          │        OrgFunnel           │      0.28
        0.6          │       ┌──────────┐         │      0.21
        0.4          │──────▶│Attenuation│────────▶│      0.14
        0.2          │       │  Layer   │         │      0.07
        0.0          │       │ ×0.35    │         │      0.00
                      │       └──────────┘         │
                      │                            │
                      │   Attenuation Factor =     │
                      │   0.35 (default)           │
                      │   + Noise ±0.02            │
                      │   + Org Hierarchy Delay    │
                      │   1~2 steps                │
```

### Attenuation Parameters

| Parameter | Description | Default | Adjustable Range |
|-----------|-------------|---------|------------------|
| `org_funnel_factor` | Perception attenuation coefficient | 0.35 | 0.10 ~ 1.00 |
| `perception_noise` | Perception noise | ±0.02 | ±0.00 ~ ±0.10 |
| `perception_lag` | Organizational delay (steps) | 1~2 | 0 ~ 5 |
| `optimism_bias` | Optimism bias bonus | +0.05 | 0.00 ~ +0.20 |

---

## 9. Output Format Comparison

| Feature | Markdown | Excel (.xlsx) | PDF (.pdf) | JSON |
|---------|----------|---------------|------------|------|
| Readability | High | Medium | High | Low |
| Programmability | Medium | High | Low | High |
| Chart Support | No | Yes | Yes | No |
| File Size | Small | Medium | Large | Small |
| Use Case | Quick reading / sharing | Data analysis / archiving | Formal presentation | API integration / analysis |

---

## 10. Tech Stack

```
┌─────────────────────────────────────────────┐
│                 Frontend                     │
│   Vanilla HTML5 + CSS3 + JavaScript (ES6)   │
│   SVG (Canvas topology, DPR-adaptive)       │
│   Fetch API (REST communication)            │
├─────────────────────────────────────────────┤
│                 Backend                      │
│   Python 3.8+                                │
│   Flask + flask-cors (HTTP server)          │
│   NumPy (Matrix operations)                  │
├─────────────────────────────────────────────┤
│          Optional Dependencies               │
│   openai (LLM API)                           │
│   optuna + fastdtw + scipy (Param. calib.)  │
├─────────────────────────────────────────────┤
│           Deployment Environment             │
│   Windows 10+                                │
│   deploy.bat one-click deploy               │
└─────────────────────────────────────────────┘
```

---

## 11. Project Scale

```
  Total Code:     12,709 lines (7,614 Python + 5,095 HTML)
  File Count:     16 core modules + 3 web files
  API Endpoints:  30 REST endpoints
  Industry Coverage: 8 industries (Food / Tech / Auto / Medical /
                      Finance / Real Estate / Education / Retail)
  Scenario Templates: ~50 crisis scenarios
  Agent Personas:    200+ synthetic personas (4 archetypes × 8 industries)
  Output Formats:    4 types (Markdown / Excel / PDF / JSON)
  Replay Support:    Full historical replay system
  Version:           v1.0.0 (through 19 development phases, A → S)
```

---

> **Document License**: Closed-source commercial, All Rights Reserved
