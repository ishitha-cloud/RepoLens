def analyze_repository(repository, contents, languages, tree):

    file_names = []
    folder_names = []

    if tree:
        for item in tree:
            path = item["path"].lower()

            if item["type"] == "blob":
                file_names.append(path)

            elif item["type"] == "tree":
                folder_names.append(path)

    analysis = {}

    analysis["README"] = any(
        name.startswith("readme") or "/readme" in name
        for name in file_names
    )

    analysis["LICENSE"] = any(
        "license" in name.split("/")[-1]
        for name in file_names
    )

    analysis["Tests"] = any(
        "test" in name.split("/")[-1] or "tests" in name.split("/")
        for name in file_names + folder_names
    )

    analysis["GitHub Actions"] = any(
        path.startswith(".github/workflows/")
        for path in file_names
    )

    analysis["Languages"] = list(languages.keys()) if languages else []

    analysis["Last Updated"] = repository.get(
        "updated_at", "Unknown"
    )

    return analysis
def calculate_health_score(analysis):

    breakdown = {
        "README": 20 if analysis["README"] else 0,
        "LICENSE": 20 if analysis["LICENSE"] else 0,
        "Tests": 20 if analysis["Tests"] else 0,
        "GitHub Actions": 20 if analysis["GitHub Actions"] else 0,
        "Languages": 20 if analysis["Languages"] else 0
    }

    total_score = sum(breakdown.values())

    return total_score, breakdown
def generate_recommendations(analysis):

    recommendations = []

    if not analysis["README"]:
        recommendations.append(
            "Add a README file to explain your project."
        )

    if not analysis["LICENSE"]:
        recommendations.append(
            "Add a LICENSE file to clarify usage permissions."
        )

    if not analysis["Tests"]:
        recommendations.append(
            "Add automated tests to improve project reliability."
        )

    if not analysis["GitHub Actions"]:
        recommendations.append(
            "Set up GitHub Actions for automated testing and workflows."
        )

    if not analysis["Languages"]:
        recommendations.append(
            "Add source code files so programming languages can be detected."
        )

    if not recommendations:
        recommendations.append(
            "Great work! All current repository health checks passed."
        )

    return recommendations
