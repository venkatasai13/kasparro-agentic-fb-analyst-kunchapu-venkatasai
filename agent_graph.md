# agent graph placeholder
Agent Architecture — Kasparro Agentic FB Ads Analyst

This document explains the complete multi-agent architecture used in this assignment.
The system follows an LLM-first, production-style pipeline with 5 core agents connected through a central orchestrator.

🔷 High-Level Architecture Diagram
                         ┌─────────────────────────┐
                         │       User Query        │
                         └────────────┬────────────┘
                                      │
                                      ▼
                         ┌─────────────────────────┐
                         │      Planner Agent      │
                         │  - Breaks query into    │
                         │    structured steps     │
                         └────────────┬────────────┘
                                      │
                                      ▼
                    ┌─────────────────────────────────┐
                    │            Orchestrator          │
                    │   - Executes planner steps      │
                    │   - Calls agents sequentially   │
                    └───────┬─────────┬─────────┬────┘
                            │         │         │
                            ▼         ▼         ▼
               ┌────────────────┐ ┌────────────────┐ ┌──────────────────┐
               │   Data Agent   │ │ Insight Agent  │ │ Evaluator Agent  │
               │ - Load CSV     │ │ - Generate     │ │ - Validate       │
               │ - Compute KPIs │ │   hypotheses   │ │   insights       │
               └───────┬────────┘ └────────┬───────┘ └─────────┬────────┘
                       │                   │                    │
                       └────────┬──────────┴──────────┬─────────┘
                                ▼                     ▼
                       ┌────────────────────────┐  ┌─────────────────────┐
                       │    Creative Agent      │  │     Final Output     │
                       │ - Generate new ideas   │  │ insights.json        │
                       │ - Creative guidance     │  │ creatives.json       │
                       └────────────────────────┘  │ report.md            │
                                                   └──────────────────────┘

🧩 Agent-by-Agent Explanation
1. Planner Agent — “Brain of the System”

Takes the user query.

Breaks it into 4–6 deterministic subtasks.

Ensures a consistent, reproducible reasoning process.

Example Output

["load_data", "summarize_kpis", "generate_insights", "evaluate", "recommend_creatives"]

2. Data Agent — “Data Loader & KPI Engine”

Loads dataset from:

data/synthetic_fb_ads_undergarments.csv


Computes key marketing KPIs:

CTR

ROAS

Purchases, Revenue

Daily/Adset performance summaries

Produces a clean summary for LLM-based reasoning.

3. Insight Agent — “Hypothesis Generator”

Uses Data Agent outputs to generate:

Hypotheses about ROAS change

Creative fatigue reasons

Audience saturation

Spend vs conversion imbalance

Examples

“ROAS decline is caused by increased CPC.”

“CTR drop is due to repetitive messaging.”

4. Evaluator Agent — “Validation Layer”

Validates hypotheses using rule-based calculations + LLM reasoning.

Adds confidence scores.

Example Output

{ "hypothesis": "CTR dropped due to creative fatigue", "confidence": 82 }

5. Creative Agent — “Creative Direction Generator”

Uses validated insights to generate:

New creative concepts

Hooks

Angles

Improved ad messaging

Better CTAs

Outputs are used to create creatives.json.

🧠 Orchestrator — The Controller

The orchestrator:

Reads planner steps

Executes them in order

Calls each agent and collects outputs

Writes results to:

/reports/insights.json  
/reports/creatives.json  
/reports/report.md  
/logs/*.json


This ensures:

Traceability

Reproducibility

Modular execution

🔁 Execution Flow
User → Planner → Orchestrator → Data Agent → Insight Agent → Evaluator → Creative Agent → Reports

📦 Generated Output Files
File	Description
reports/insights.json	Final validated insights
reports/creatives.json	Creative recommendations
reports/report.md	Human-readable analysis
logs/*.json	Execution logs for observability