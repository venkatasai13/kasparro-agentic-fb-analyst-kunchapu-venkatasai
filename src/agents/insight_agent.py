# insight agent
class InsightAgent:
    def generate_insights(self, plan, summary):
        insights = []

        if summary["roas_mean"] < 2:
            insights.append("ROAS is below expected benchmark → possible creative fatigue")

        if summary["ctr_mean"] < 0.01:
            insights.append("CTR is low → ads are not engaging")

        if summary["spend_mean"] > 500:
            insights.append("High spend campaigns may be inefficient")

        return insights
