from src.stats import create_skill_stats, analyze_demand


def test_analyze_demand():
    offers = [
        {"description": "We are looking for a JavaScript developer"},
        {"description": "Backend role with Java and SQL"},
        {"description": "Python, SQL and C++ experience"},
        {"description": "Experience with PostgreSQL is a plus"},
        {"description": "You will work with SQL and MySQL databases"},
    ]
    synonyms = {
        "Java": ["java"],
        "JavaScript": ["javascript"],
        "Python": ["python"],
        "SQL": ["sql", "postgresql", "postgres", "mysql"],
        "C++": ["c++"],
    }
    languages = create_skill_stats(synonyms)
    for language in languages:
        languages[language] += 1
    analyze_demand(offers, languages, synonyms)
    assert languages["Java"] == 1
    assert languages["JavaScript"] == 1
    assert languages["SQL"] == 4
    assert languages["Python"] == 1
    assert languages["C++"] == 1
