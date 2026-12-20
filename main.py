
from app.github_api import (
    get_repository_data,
    get_repository_contents,
    get_repository_languages,
    get_repository_tree
)

from app.analyzer import (
    analyze_repository,
    calculate_health_score,
    generate_recommendations
)

# Get GitHub repository URL
github_url = input("Enter GitHub Repository URL: ").strip()
github_url = github_url.rstrip("/")

# Extract owner and repository name
parts = github_url.replace(
    "https://github.com/", ""
).split("/")

if len(parts) == 2 and all(parts):
    owner = parts[0]
    repo = parts[1].removesuffix(".git")
else:
    print("Invalid GitHub repository URL.")
    exit()

print("\nAnalyzing GitHub Repository...\n")

# Fetch repository information
repository = get_repository_data(owner, repo)

if repository is not None:

    contents = get_repository_contents(owner, repo)
    languages = get_repository_languages(owner, repo)
    tree = get_repository_tree(owner, repo)

    if (
        contents is not None
        and languages is not None
        and tree is not None
    ):

        # Analyze repository
        analysis = analyze_repository(
            repository,
            contents,
            languages,
            tree
        )

        # Calculate health score
        health_score, breakdown = calculate_health_score(analysis)

        print("\nREPOSITORY HEALTH SCORE")
        print("-----------------------")
        print(f"Total Score: {health_score}/100")

        # Display score breakdown
        print("\nSCORE BREAKDOWN")
        print("-----------------------")

        for category, points in breakdown.items():
            print(f"{category}: {points}/20")

        # Display repository analysis
        print("\nREPOSITORY ANALYSIS")
        print("-------------------")

        for feature, result in analysis.items():
            print(f"{feature}: {result}")

        # Generate recommendations
        recommendations = generate_recommendations(analysis)

        print("\nREPOSITORY RECOMMENDATIONS")
        print("--------------------------")

        for recommendation in recommendations:
            print("-", recommendation)

    else:
        print("Could not retrieve all repository information. Please try again.")

else:
    print("Could not retrieve repository information.")
