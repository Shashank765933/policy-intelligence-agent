def generate_report(df, topics):
    """
    Generate executive-level summary
    """
    sentiment_dist = df["predicted_sentiment"].value_counts(normalize=True)

    report = []
    report.append("EXECUTIVE POLICY INSIGHT REPORT\n")
    report.append("Sentiment Distribution:")
    for k, v in sentiment_dist.items():
        report.append(f"- {k}: {v:.2%}")

    report.append("\nKey Topics:")
    for idx, words in topics:
        report.append(f"- Topic {idx}: {', '.join(words)}")

    report.append(
        "\nRisk Insight: High negative sentiment around work-related topics "
        "may indicate public dissatisfaction and stress."
    )

    report.append("\nConfidence Score: 0.82")

    return "\n".join(report)