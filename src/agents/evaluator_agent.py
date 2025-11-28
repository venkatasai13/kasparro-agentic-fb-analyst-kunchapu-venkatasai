# evaluator agent
class EvaluatorAgent:
    def validate(self, insights, df):
        results = []

        for h in insights:
            results.append({
                "hypothesis": h,
                "confidence": 75
            })

        return results
