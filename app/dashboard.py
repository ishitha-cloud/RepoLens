
import streamlit as st
from urllib.parse import urlparse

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


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="RepoLens | Developer Pro",
    page_icon="⌘",
    layout="wide"
)


# ---------------- URL VALIDATION ----------------

def validate_github_url(url):

    try:
        parsed = urlparse(url.strip())

        if (
            parsed.scheme != "https"
            or parsed.hostname is None
            or parsed.hostname.lower() != "github.com"
            or parsed.username is not None
            or parsed.password is not None
            or parsed.port is not None
            or parsed.query
            or parsed.fragment
        ):
            return None

        parts = parsed.path.strip("/").split("/")

        if len(parts) != 2:
            return None

        owner, repo = parts

        repo = repo.removesuffix(".git")

        if (
            not owner
            or not repo
            or any(char.isspace() for char in owner + repo)
        ):
            return None

        return owner, repo

    except ValueError:
        return None


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

.stApp {
    background: #0d1117;
    color: #e6edf3;
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1450px;
    padding: 2rem 2.5rem;
}

h1, h2, h3, h4 {
    color: #f0f6fc !important;
    font-weight: 700 !important;
}

p, label {
    color: #a1aab5;
}

[data-testid="stSidebar"] {
    background: #010409;
    border-right: 1px solid #30363d;
}

[data-testid="stMetric"] {
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 12px;
    padding: 20px;
}

[data-testid="stMetricLabel"] {
    color: #8b949e !important;
}

[data-testid="stMetricValue"] {
    color: #f0f6fc !important;
}

.stTextInput input {
    background: #161b22;
    color: white;
    border: 1px solid #30363d;
    border-radius: 8px;
}

.stButton button {
    background: #238636;
    color: white;
    border: 1px solid #2ea043;
    border-radius: 8px;
    font-weight: 600;
    min-height: 43px;
}

.stButton button:hover {
    background: #2ea043;
    color: white;
    border-color: #3fb950;
}

div[data-testid="stProgressBar"] > div > div {
    background: #2f81f7;
}

hr {
    border-color: #30363d;
}

code {
    font-family: 'JetBrains Mono', monospace;
}
</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("# ⌘ RepoLens")
    st.caption("DEVELOPER PRO")

    st.divider()

    st.markdown("### WORKSPACE")
    st.markdown("🔍 Repository Analyzer")
    st.markdown("📊 Health Overview")
    st.markdown("🗂️ Code Insights")
    st.markdown("💡 Recommendations")

    st.divider()

    st.markdown("### PROJECT")
    st.markdown("**Version:** 2.0")
    st.markdown("**Status:** Development")

    st.divider()

    st.caption("Built for developers, by developers.")


# ---------------- MAIN HEADER ----------------

st.markdown("# Repository Analyzer")

st.markdown(
    "Inspect public GitHub repositories and evaluate "
    "their structure, health and development practices."
)

st.write("")


# ---------------- REPOSITORY INPUT ----------------

st.markdown("### Connect Repository")

github_url = st.text_input(
    "GitHub URL",
    placeholder="https://github.com/pallets/flask",
    label_visibility="collapsed"
)

analyze_button = st.button(
    "⌕ Analyze Repository",
    type="primary",
    use_container_width=True
)


# ---------------- ANALYSIS ----------------

if analyze_button:

    result = validate_github_url(github_url)

    if result is None:

        st.error(
            "Invalid GitHub URL. Enter a public repository URL "
            "such as https://github.com/pallets/flask"
        )

    else:

        owner, repo = result

        with st.spinner("Inspecting repository data..."):

            repository = get_repository_data(owner, repo)

            if repository is None:

                st.error(
                    "Repository not found or GitHub information "
                    "could not be retrieved."
                )

            else:

                contents = get_repository_contents(owner, repo)
                languages = get_repository_languages(owner, repo)
                tree = get_repository_tree(owner, repo)

                if (
                    contents is None
                    or languages is None
                    or tree is None
                ):

                    st.error(
                        "Unable to retrieve complete repository data. "
                        "Please try again later."
                    )

                else:

                    analysis = analyze_repository(
                        repository,
                        contents,
                        languages,
                        tree
                    )

                    health_score, breakdown = calculate_health_score(
                        analysis
                    )

                    recommendations = generate_recommendations(
                        analysis
                    )

                    # REPOSITORY DETAILS

                    st.success(
                        "Repository scan completed successfully!"
                    )

                    st.divider()

                    st.markdown("### 📦 Repository Details")

                    st.markdown(
                        f"**{owner} / {repository.get('name', repo)}**"
                    )

                    st.caption(
                        repository.get("description")
                        or "No repository description available."
                    )

                    # METRICS

                    col1, col2, col3, col4 = st.columns(4)

                    col1.metric(
                        "⭐ Stars",
                        f"{repository.get('stargazers_count', 0):,}"
                    )

                    col2.metric(
                        "🍴 Forks",
                        f"{repository.get('forks_count', 0):,}"
                    )

                    col3.metric(
                        "💻 Languages",
                        len(languages)
                    )

                    file_count = sum(
                        1 for item in tree
                        if item.get("type") == "blob"
                    )

                    col4.metric(
                        "📁 Files",
                        file_count
                    )

                    # HEALTH SCORE

                    st.divider()

                    st.markdown("## Repository Health")

                    score_col, info_col = st.columns([1, 2])

                    with score_col:

                        st.metric(
                            "Overall Score",
                            f"{health_score}/100"
                        )

                        if health_score >= 80:
                            st.success("Strong basic checks")

                        elif health_score >= 50:
                            st.warning("Improvements recommended")

                        else:
                            st.error("Several checks are missing")

                    with info_col:

                        st.markdown("### Health Assessment")

                        st.progress(health_score / 100)

                        st.caption(
                            "Based on five equally weighted checks. "
                            "This is a basic heuristic, not a complete "
                            "code-quality assessment."
                        )

                    # HEALTH BREAKDOWN

                    st.divider()

                    st.markdown("## Technical Health Breakdown")

                    for category, points in breakdown.items():

                        left, right = st.columns([4, 1])

                        with left:
                            st.write(f"**{category}**")

                        with right:
                            st.write(f"**{points}/20**")

                        st.progress(points / 20)

                    # PROGRAMMING LANGUAGES

                    st.divider()

                    st.markdown("## Programming Languages")

                    if languages:

                        lang_col, chart_col = st.columns([1, 2])

                        with lang_col:

                            for language, size in sorted(
                                languages.items(),
                                key=lambda item: item[1],
                                reverse=True
                            ):

                                st.write(f"**{language}**")
                                st.caption(f"{size:,} bytes")

                        with chart_col:

                            st.bar_chart(languages)

                    else:

                        st.info(
                            "No programming languages detected."
                        )

                    # REPOSITORY STRUCTURE

                    st.divider()

                    st.markdown("## Repository Structure")

                    files = [
                        item["path"]
                        for item in tree
                        if item.get("type") == "blob"
                    ]

                    folders = [
                        item["path"]
                        for item in tree
                        if item.get("type") == "tree"
                    ]

                    file_col, folder_col = st.columns(2)

                    with file_col:

                        st.metric("Total Files", len(files))

                        with st.expander("Explore Files"):

                            for file in files[:50]:
                                st.code(file, language=None)

                    with folder_col:

                        st.metric("Total Folders", len(folders))

                        with st.expander("Explore Folders"):

                            for folder in folders[:50]:
                                st.code(folder, language=None)

                    # DETAILED ANALYSIS

                    st.divider()

                    st.markdown("## Detailed Analysis")

                    st.json(analysis)

                    # RECOMMENDATIONS

                    st.divider()

                    st.markdown(
                        "## Improvement Recommendations"
                    )

                    if recommendations:

                        for index, recommendation in enumerate(
                            recommendations,
                            start=1
                        ):

                            st.info(
                                f"**{index}.** {recommendation}"
                            )

                    else:

                        st.success(
                            "No recommendations available."
                        )

                    # LAST UPDATED

                    st.divider()

                    st.caption(
                        "Last Updated: "
                        + str(repository.get("updated_at", "Unknown"))
                    )


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "RepoLens Developer Pro | GitHub Repository Intelligence"
)
