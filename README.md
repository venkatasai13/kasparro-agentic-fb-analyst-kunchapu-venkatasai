# README placeholder
Kasparro — Agentic Facebook Ads Performance Analyst
Applied AI Engineer Assignment — Kunchapu Venkata Sai
🚀 Overview

This project implements a multi-agent system that analyzes Facebook Ads performance, diagnoses ROAS fluctuations, and generates data-backed creative recommendations.

The system follows the Kasparro assignment architecture:

Planner Agent → Breaks down the user query

Data Agent → Loads CSV + summarizes KPIs

Insight Agent → Generates performance hypotheses

Evaluator Agent → Validates hypotheses with real data

Creative Agent → Generates new creative ideas

Orchestrator → Connects all agents into one pipeline

Running:

python run.py "Analyze ROAS drop"


Produces:

reports/insights.json

reports/creatives.json

reports/report.md

logs/

📁 Folder Structure
kasparro-agentic-fb-analyst-VenkataSai/
│
├── config/
├── data/
│   └── synthetic_fb_ads_undergarments.csv
├── logs/
├── prompts/
├── reports/
│   ├── insights.json
│   ├── creatives.json
│   └── report.md
│
├── src/
│   ├── agents/
│   │   ├── planner_agent.py
│   │   ├── data_agent.py
│   │   ├── insight_agent.py
│   │   ├── evaluator_agent.py
│   │   └── creative_agent.py
│   ├── orchestrator.py
│   └── utils/
│
├── tests/
├── run.py
└── requirements.txt

▶️ How to Run
1️⃣ Create virtual environment
python -m venv venv

2️⃣ Activate (Windows)
venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run the analysis
python run.py "Analyze ROAS drop"


Outputs will appear in reports/.

🧠 Agent Description
Planner Agent

Breaks query into: load data → compute metrics → detect ROAS issues → generate hypotheses → validate → recommend creatives.

Data Agent

Loads CSV and calculates overall:

CTR

ROAS

Spend

Revenue

Insight Agent

Generates hypotheses such as:

Low CTR → weak creative messaging

Low ROAS → audience/creative fatigue

Evaluator Agent

Gives confidence scores for each hypothesis.

Creative Agent

Suggests new creative directions for underperforming adsets.

📊 Example Outputs
insights.json
[
  {
    "hypothesis": "ROAS is below expected benchmark → possible creative fatigue",
    "confidence": 75
  }
]

creatives.json
[
  "Try bold product-focused headline",
  "Shorter CTA buttons for faster action",
  "Customer testimonial based messaging"
]

🔖 Version

Submission includes:

Clean folder structure

Required reports

Agent architecture

v1.0 release

✍️ Author

Kunchapu Venkata Sai
Applied AI Engineer — Kasparro Assignment