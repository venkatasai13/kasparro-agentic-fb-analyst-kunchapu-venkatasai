from src.agents.planner_agent import PlannerAgent
from src.agents.data_agent import DataAgent
from src.agents.insight_agent import InsightAgent
from src.agents.evaluator_agent import EvaluatorAgent
from src.agents.creative_agent import CreativeAgent

class Orchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.data_agent = DataAgent()
        self.insight_agent = InsightAgent()
        self.evaluator = EvaluatorAgent()
        self.creative_agent = CreativeAgent()

    def run(self, query):
        plan = self.planner.create_plan(query)

        summary, df = self.data_agent.load_and_summarize()

        insights = self.insight_agent.generate_insights(plan, summary)

        evaluated = self.evaluator.validate(insights, df)

        creatives = self.creative_agent.generate(df)

        report = self._generate_report(plan, evaluated, creatives)

        return {
            "insights": evaluated,
            "creatives": creatives,
            "report": report
        }

    def _generate_report(self, plan, insights, creatives):
        md = "# FB Ads Performance Report\n\n"
        md += "## Steps Taken\n" + plan + "\n\n"

        md += "## Insights\n"
        for i in insights:
            md += f"- {i['hypothesis']} (Confidence: {i['confidence']}%)\n"

        md += "\n## Creative Recommendations\n"
        for c in creatives:
            md += f"- {c}\n"

        return md
