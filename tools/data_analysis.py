import statistics
import random


def analyze_startup_data(context: str):
    """
    Simulated data analysis tool.

    Generates sample metrics and computes insights.
    """

    # simulated dataset
    scores = [random.randint(50, 95) for _ in range(20)]
    funding = [random.randint(100000, 5000000) for _ in range(20)]

    return {
        "average_score": round(statistics.mean(scores), 2),
        "median_score": statistics.median(scores),
        "top_score": max(scores),
        "average_funding": round(statistics.mean(funding), 2),
        "sample_size": len(scores),
        "analysis_context": context
    }
