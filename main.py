from ai_engine.analyzer import analyze_pipeline

def load_logs():

    with open("logs/pipeline_log.txt", "r") as file:
        return file.read()


def save_report(report):

    with open("reports/analysis_report.txt", "w") as file:
        file.write(report)


def main():

    print("Loading pipeline logs...")

    logs = load_logs()

    print("Analyzing with AI...")

    report = analyze_pipeline(logs)

    print("\nAI Analysis:\n")
    print(report)

    save_report(report)

    print("\nReport saved in reports folder")


if __name__ == "__main__":
    main()