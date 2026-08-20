def generate_reason(candidate):
    """
    Generate a clear explanation for a candidate's ranking.
    """

    final_score = candidate["final_score"]
    skill_score = candidate["skill_score"]
    experience_score = candidate["experience_score"]
    education_score = candidate["education_score"]
    nlp_score = candidate["nlp_score"]

    matched_skills = candidate["matched_skills"]
    missing_skills = candidate["missing_skills"]

    reasons = []

    # -----------------------------
    # Skill analysis
    # -----------------------------

    if skill_score >= 80:
        reasons.append(
            "strong technical skill match"
        )

    elif skill_score >= 50:
        reasons.append(
            "moderate technical skill match"
        )

    else:
        reasons.append(
            "limited technical skill match"
        )

    # -----------------------------
    # Experience analysis
    # -----------------------------

    if experience_score >= 100:
        reasons.append(
            "meets or exceeds the required experience"
        )

    elif experience_score > 0:
        reasons.append(
            "has some relevant experience but "
            "does not fully meet the requirement"
        )

    else:
        reasons.append(
            "does not have the required experience"
        )

    # -----------------------------
    # Education analysis
    # -----------------------------

    if education_score >= 100:
        reasons.append(
            "has the required bachelor's-level education"
        )

    else:
        reasons.append(
            "does not clearly meet the education requirement"
        )

    # -----------------------------
    # NLP analysis
    # -----------------------------

    if nlp_score >= 50:
        reasons.append(
            "strong overall textual similarity with the JD"
        )

    elif nlp_score >= 30:
        reasons.append(
            "moderate textual similarity with the JD"
        )

    else:
        reasons.append(
            "low textual similarity with the JD"
        )

    # -----------------------------
    # Build explanation
    # -----------------------------

    explanation = (
        f"Final score: {final_score:.2f}%. "
        + "; ".join(reasons)
        + "."
    )

    # -----------------------------
    # Missing skills
    # -----------------------------

    if missing_skills:

        explanation += (
            " Missing skills include: "
            + ", ".join(missing_skills)
            + "."
        )

    else:

        explanation += (
            " The candidate matches all listed required skills."
        )

    return explanation