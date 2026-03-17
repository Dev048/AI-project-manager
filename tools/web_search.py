import random


def search_web(query: str):
    """
    Simulated web research tool.

    Returns structured research insights that an agent can use.
    """

    example_sources = [
        "TechCrunch startup reports",
        "YC startup library",
        "Harvard Business Review analysis",
        "CB Insights market research",
        "McKinsey startup ecosystem report"
    ]

    example_points = [
        "Successful startups often validate market demand early.",
        "Investor interest correlates strongly with traction metrics.",
        "Founding team experience significantly impacts success rate.",
        "Clear monetization strategy increases survival probability.",
        "Market timing is a major predictor of growth."
    ]

    return {
        "query": query,
        "sources": random.sample(example_sources, 3),
        "key_points": random.sample(example_points, 3),
        "confidence": round(random.uniform(0.7, 0.95), 2)
    }
