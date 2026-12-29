
def score_story(headline, summary):

    text = (headline + " " + summary).lower()

    positive_keywords = [
        "save", "rescued", "help", "hope", "free",
        "improve", "success", "breakthrough", "reduced",
        "reunite", "volunteer", "kindness"
    ]

    human_goodness_keywords = [
        "community", "neighbor", "families", "children",
        "volunteer", "helping", "donate", "rescue",
        "support", "student"
    ]

    wider_impact_keywords = [
        "environment", "climate", "water", "health",
        "education", "research", "technology", "university",
        "medical", "sustainable"
    ]

    positive_score = sum(
        1 for word in positive_keywords if word in text
    )

    human_score = sum(
        1 for word in human_goodness_keywords if word in text
    )

    impact_score = sum(
        1 for word in wider_impact_keywords if word in text
    )

    total_score = positive_score + human_score + impact_score

    return {
        "positive_score": positive_score,
        "human_score": human_score,
        "impact_score": impact_score,
        "total_score": total_score
    }


