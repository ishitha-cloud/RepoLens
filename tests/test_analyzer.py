
from app.analyzer import (
    calculate_health_score,
    generate_recommendations
)


def test_perfect_health_score():

    analysis = {
        "README": True,
        "LICENSE": True,
        "Tests": True,
        "GitHub Actions": True,
        "Languages": ["Python"]
    }

    score, breakdown = calculate_health_score(analysis)

    assert score == 100
    assert breakdown["README"] == 20
    assert breakdown["LICENSE"] == 20


def test_zero_health_score():

    analysis = {
        "README": False,
        "LICENSE": False,
        "Tests": False,
        "GitHub Actions": False,
        "Languages": []
    }

    score, breakdown = calculate_health_score(analysis)

    assert score == 0


def test_missing_readme_recommendation():

    analysis = {
        "README": False,
        "LICENSE": True,
        "Tests": True,
        "GitHub Actions": True,
        "Languages": ["Python"]
    }

    recommendations = generate_recommendations(analysis)

    assert any("README" in item for item in recommendations)


def test_all_checks_passed():

    analysis = {
        "README": True,
        "LICENSE": True,
        "Tests": True,
        "GitHub Actions": True,
        "Languages": ["Python"]
    }

    recommendations = generate_recommendations(analysis)

    assert len(recommendations) > 0
