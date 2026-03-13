def calculate_quality_score(analysis_results, ai_results):

    base_score = 10.0

    lint_penalty = 0
    complexity_penalty = 0
    security_penalty = 0
    ai_penalty = 0

    # -------------------------
    # Static analysis penalties
    # -------------------------

    for result in analysis_results:

        complexity = result.get("complexity", 0)

        issues = result.get("issues", [])

        # complexity penalty
        complexity_penalty += complexity * 0.05

        # lint / structural issues
        lint_penalty += len(issues) * 0.2

        for issue in issues:

            text = issue.get("issue", "").lower()

            if "secret" in text:
                security_penalty += 1

    # -------------------------
    # AI review penalties
    # -------------------------

    for result in ai_results:

        bugs = result.get("bugs", [])
        optimizations = result.get("optimizations", [])
        readability = result.get("readability", [])

        ai_penalty += len(bugs) * 0.5
        ai_penalty += len(optimizations) * 0.2
        ai_penalty += len(readability) * 0.1

    # -------------------------
    # Final score calculation
    # -------------------------

    total_penalty = (
        lint_penalty +
        complexity_penalty +
        security_penalty +
        ai_penalty
    )

    final_score = base_score - total_penalty

    if final_score < 0:
        final_score = 0

    if final_score > 10:
        final_score = 10

    return round(final_score, 2)