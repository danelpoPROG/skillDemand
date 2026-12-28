from src.stats import *

def test_analyze_demand():
    offers = [
    {"description": "We are looking for a JavaScript developer"},
    {"description": "Backend role with Java and SQL"},
    {"description": "Python, SQL and C++ experience"},
    ]
    languages = {"java": 5, "javascript": 3, "python": 7, "sql": 2, "c++": 9}
    analyze_demand(offers, languages)
    assert languages["java"] == 1
    assert languages["javascript"] == 1
    assert languages["sql"] == 2
    assert languages["python"] == 1
    assert languages["c++"] == 1
