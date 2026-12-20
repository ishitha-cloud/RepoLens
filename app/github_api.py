
import requests


def get_repository_data(owner, repo):
    """Fetch basic repository information."""

    url = f"https://api.github.com/repos/{owner}/{repo}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.json()

        elif response.status_code == 404:
            print("Repository not found.")

        elif response.status_code == 403:
            print("GitHub API rate limit exceeded or access denied.")

        else:
            print("Error:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)

    return None


def get_repository_contents(owner, repo):
    """Fetch repository files and folders."""

    url = f"https://api.github.com/repos/{owner}/{repo}/contents"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.json()

        print("Could not fetch contents:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)

    return None


def get_repository_languages(owner, repo):
    """Fetch programming languages."""

    url = f"https://api.github.com/repos/{owner}/{repo}/languages"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.json()

        print("Could not fetch languages:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)

    return None
def get_repository_tree(owner, repo):
    """Fetch the complete repository file structure."""

    url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/HEAD?recursive=1"

    try:
        response = requests.get(url, timeout=15)

        if response.status_code == 200:
            return response.json().get("tree", [])

        print("Could not fetch repository tree:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)

    return None
