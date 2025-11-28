# main runner placeholder
import json
from src.orchestrator import Orchestrator

def main():
    import sys
    if len(sys.argv) < 2:
        print("Usage: python run.py \"Your Query\"")
        return

    user_query = sys.argv[1]

    orchestrator = Orchestrator()

    # Run full agent pipeline
    output = orchestrator.run(user_query)

    # Save insights
    with open("reports/insights.json", "w") as f:
        json.dump(output["insights"], f, indent=4)

    # Save creative recommendations
    with open("reports/creatives.json", "w") as f:
        json.dump(output["creatives"], f, indent=4)

    # Save summary report
    with open("reports/report.md", "w") as f:
        f.write(output["report"])

    print("\n🎉 Finished! Outputs generated inside /reports and /logs\n")

if __name__ == "__main__":
    main()
