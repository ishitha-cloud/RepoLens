#  RepoLens – GitHub Repository Health Analyzer

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![GitHub API](https://img.shields.io/badge/API-GitHub-black)
![Status](https://img.shields.io/badge/Status-Active-success)


**Analyze. Evaluate. Improve.**

RepoLens is a Python-based tool that analyzes public GitHub repositories, evaluates their basic development practices, calculates a repository health score and generates improvement recommendations.

It provides an interactive dashboard built using Streamlit.

##  Features

- GitHub API integration
- Automatic repository analysis
- README and LICENSE detection
- Test file detection
- GitHub Actions workflow detection
- Programming language analysis
- Repository health score out of 100
- Automated improvement recommendations
- Interactive Streamlit dashboard
- Repository file and folder exploration
- GitHub URL validation

## Technologies Used

- Python
- GitHub REST API
- Streamlit
- Requests
- Pandas
- Matplotlib
- Pytest

##  Project Structure

```text
RepoLens/
│
├── app/
│   ├── __init__.py
│   ├── github_api.py
│   ├── analyzer.py
│   ├── report.py
│   └── dashboard.py
│
├── tests/
│   └── test_analyzer.py
│
├── screenshots/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

##  Installation

**1. Clone the repository**

```bash
git clone https://github.com/ishitha-cloud!/RepoLens.git
```

**2. Open the project folder**

```bash
cd RepoLens
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the environment (Windows)**

```powershell
.\venv\Scripts\Activate.ps1
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run RepoLens**

```bash
python -m streamlit run app/dashboard.py
```

##  Health Score

RepoLens evaluates five basic repository features:

| Feature | Score |
|---|---:|
| README | 20 |
| LICENSE | 20 |
| Tests | 20 |
| GitHub Actions | 20 |
| Programming Languages | 20 |
| **Total** | **100** |

The score is a basic heuristic and does not represent a complete code-quality or security audit.

##  How to Use

1. Launch the RepoLens dashboard.
2. Enter a public GitHub repository URL.
3. Click Analyze Repository.
4. View repository statistics and health score.
5. Explore programming languages and repository structure.
6. Read the generated improvement recommendations.

**Example repository:**

https://github.com/pallets/flask

##  Run Tests

```bash
python -m pytest tests/test_analyzer.py -v
```

##  Future Enhancements

- Advanced code quality analysis
- Dependency analysis
- Security checks
- Exportable analysis reports
- Historical health score tracking

##  Project Information

**Project Name:** RepoLens

**Category:** Python / Developer Tools

**Interface:** Streamlit

**Purpose:** GitHub Repository Health Analysis

---

RepoLens – Analyze repositories. Discover insights. Build better software.
## 📸 Project Screenshots

### Dashboard
![Screenshot 1](screenshots/SS1.PNG)

### Repository Analysis
![Screenshot 2](screenshots/SS2.PNG)

### Health Score
![Screenshot 3](screenshots/SS3.PNG)

### Language Distribution
![Screenshot 4](screenshots/SS4.PNG)

### Repository Details
![Screenshot 5](screenshots/SS5.PNG)

### Recommendations
![Screenshot 6](screenshots/SS6.PNG)

### Additional Dashboard View
![Screenshot 7](screenshots/SS7.PNG)