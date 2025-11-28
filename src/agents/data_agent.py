# data agent
import pandas as pd

class DataAgent:
    def load_and_summarize(self):
        df = pd.read_csv("data/synthetic_fb_ads_undergarments.csv")

        summary = {
            "spend_mean": df["spend"].mean(),
            "ctr_mean": df["ctr"].mean(),
            "roas_mean": df["roas"].mean(),
            "total_spend": df["spend"].sum(),
            "total_revenue": df["revenue"].sum(),
        }

        return summary, df
