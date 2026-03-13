def generate_review_report(repo_name, pr_number, analysis_results, ai_results, score):

    report = []

    report.append("## 🤖 AI Code Review Report")
    report.append("")
    report.append(f"Repository: **{repo_name}**")
    report.append(f"Pull Request: **#{pr_number}**")
    report.append("")
    report.append("---")
    report.append("")

    # -----------------------------
    # Static Analysis Section
    # -----------------------------

    report.append("### 🔍 Static Analysis Findings")
    report.append("")

    if not analysis_results:
        report.append("No static analysis issues detected.")
    else:
        for result in analysis_results:

            filename = result.get("file")
            complexity = result.get("complexity", 0)
            issues = result.get("issues", [])

            report.append(f"**File:** `{filename}`")
            report.append(f"- Estimated Complexity: **{complexity}**")

            if issues:
                for issue in issues:
                    line = issue.get("line")
                    message = issue.get("issue")
                    report.append(f"- Line {line}: {message}")
            else:
                report.append("- No structural issues found")

            report.append("")

    report.append("---")
    report.append("")

    # -----------------------------
    # AI Review Section
    # -----------------------------

    report.append("### 🧠 AI Code Insights")
    report.append("")

    if not ai_results:
        report.append("No AI suggestions generated.")
    else:

        for result in ai_results:

            filename = result.get("file")

            bugs = result.get("bugs", [])
            optimizations = result.get("optimizations", [])
            readability = result.get("readability", [])
            algorithms = result.get("algorithm_suggestions", [])

            report.append(f"**File:** `{filename}`")

            if bugs:
                report.append("**Potential Bugs:**")
                for bug in bugs:
                    report.append(f"- {bug}")

            if optimizations:
                report.append("**Optimization Suggestions:**")
                for opt in optimizations:
                    report.append(f"- {opt}")

            if readability:
                report.append("**Readability Improvements:**")
                for r in readability:
                    report.append(f"- {r}")

            if algorithms:
                report.append("**Algorithm Improvements:**")
                for algo in algorithms:
                    report.append(f"- {algo}")

            report.append("")

    report.append("---")
    report.append("")

    # -----------------------------
    # Final Score
    # -----------------------------

    report.append("### 📊 Code Quality Score")
    report.append("")
    report.append(f"**Overall Score: {score} / 10**")

    if score >= 8:
        report.append("🟢 Excellent code quality.")
    elif score >= 6:
        report.append("🟡 Moderate issues detected.")
    else:
        report.append("🔴 Significant improvements recommended.")

    report.append("")
    report.append("---")
    report.append("")
    report.append("_Generated automatically by AI Code Review Bot._")

    return "\n".join(report)