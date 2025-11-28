# creative agent
class CreativeAgent:
    def generate(self, df):
        low_ctr_df = df[df["ctr"] < 0.01]

        creatives = [
            "Try bold product-focused headline",
            "Use shorter punchy CTA",
            "Add customer testimonial text",
            "Use value-based messaging with offer"
        ]

        return creatives
