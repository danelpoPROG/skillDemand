# skillDemand

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-database-003B57?logo=sqlite&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)
[![Tests](https://github.com/danelpoPROG/skillDemand/actions/workflows/tests.yml/badge.svg)](https://github.com/danelpoPROG/skillDemand/actions/workflows/tests.yml)

A Python program that collects real job offers and shows which programming languages and tools tech companies in Europe are asking for.

<p align="center">
  <img src="docs/language_charts/ranking_Europe.png" alt="Programming languages demand in Europe" width="49%">
  <img src="docs/tools_charts/ranking_Europe.png" alt="Tech tools demand in Europe" width="49%">
</p>

**Contents:** [Why I built this](#why-i-built-this) · [How it works](#how-it-works) · [Results](#results) · [How to run it](#how-to-run-it) · [Configuration](#configuration) · [Project structure](#project-structure) · [Tests](#tests) · [Limitations](#limitations)

## WHY I BUILT THIS

I am tired of seeing so many videos about technologies that are supposed to change the world. I am in the third year of a double degree in Business Administration and Computer Engineering, and all this information just confused me and kept me from having a clear learning goal. So I decided to face the problem by building my own tool to analyze what the job market is actually looking for, because at the end of the day, companies are the ones trying to stay one step ahead.

## HOW IT WORKS

1. **Collects** job offers from two APIs, [Arbeitnow](https://www.arbeitnow.com) and [Greenhouse](https://www.greenhouse.com), requesting both in parallel to save time.
2. **Saves** them in a SQLite database without repeating any. Each offer remembers which API it came from (`source`) and the first and last day the program saw it (`first_seen` and `last_seen`). When an offer appears again, only `last_seen` changes.
3. **Keeps only the active offers:** the ones seen in the last 30 days. Older offers stay in the database, but they stop counting, so the results show what companies are asking for now. It also groups the jobs that a company publishes in several countries, so each one counts only once.
4. **Filters** the offers to keep only tech jobs in European countries: the title must contain a tech keyword (like "developer" or "data") and none of the blocked ones (like "sales" or "recruiter"), and the location must match one of the European countries or cities as a whole word, so "UK" does not match "Ukraine".
5. **Counts** how many offers mention each language and each tool, and draws two charts for Europe: one for languages and one for tools. Each one can have several names, so "PostgreSQL" and "MySQL" count as SQL and "Google Cloud" counts as GCP, and an offer counts only once for each of them.
6. **Asks** which country you are interested in and draws the same two charts for it, so you can compare them.

```mermaid
flowchart LR
    A[Arbeitnow API] --> C[(SQLite)]
    B[Greenhouse API] --> C
    C --> D[Active offers<br/>last 30 days]
    D --> E[Tech jobs<br/>in Europe]
    E --> F[Rankings<br/>and charts]
```

## RESULTS

Data from 1 January 2027, with 554 active tech offers in Europe. The three countries I am most interested in are next to it:

| Language | Europe (554) | Ireland (91) | Netherlands (87) | Switzerland (58) |
|---|---|---|---|---|
| Python | 38.3% | 18.7% | 44.8% | 31.0% |
| SQL | 28.7% | 28.6% | 32.2% | 22.4% |
| Java | 20.9% | 49.5% | 25.3% | 15.5% |
| TypeScript | 13.5% | 9.9% | 9.2% | 8.6% |
| C++ | 11.2% | 14.3% | 13.8% | 6.9% |
| JavaScript | 6.9% | 14.3% | 2.3% | 3.4% |
| PHP | 1.6% | 0.0% | 2.3% | 0.0% |

| Tool | Europe (554) | Ireland (91) | Netherlands (87) | Switzerland (58) |
|---|---|---|---|---|
| AWS | 23.3% | 50.5% | 25.3% | 6.9% |
| CI/CD | 23.3% | 18.7% | 26.4% | 25.9% |
| Kubernetes | 19.7% | 23.1% | 23.0% | 22.4% |
| GCP | 17.7% | 34.1% | 27.6% | 8.6% |
| Azure | 15.7% | 33.0% | 18.4% | 17.2% |
| Terraform | 12.8% | 15.4% | 12.6% | 17.2% |
| Docker | 10.6% | 11.0% | 11.5% | 8.6% |
| Linux | 9.7% | 5.5% | 5.7% | 20.7% |
| Git | 6.9% | 0.0% | 4.6% | 6.9% |

What I take from these offers:

- **Python and SQL** are the most requested languages in Europe, and SQL appears in between 22% and 33% of the offers in every one of these countries.
- **Ireland is different:** Java is asked for in half of the offers, and the cloud (AWS, GCP, Azure) appears much more than anywhere else.
- **The cloud and CI/CD** appear more often than most languages, so knowing a language is not enough: companies also want people who can deploy what they build.

These numbers only describe the offers I collected, not the whole European market (see the [limitations](#limitations) below).

### Charts by country

| Country | Languages | Tools |
|---|---|---|
| Ireland | [chart](docs/language_charts/ranking_Ireland.png) | [chart](docs/tools_charts/ranking_Ireland.png) |
| Netherlands | [chart](docs/language_charts/ranking_Netherlands.png) | [chart](docs/tools_charts/ranking_Netherlands.png) |
| Switzerland | [chart](docs/language_charts/ranking_Switzerland.png) | [chart](docs/tools_charts/ranking_Switzerland.png) |
| United Kingdom | [chart](docs/language_charts/ranking_United_Kingdom.png) | [chart](docs/tools_charts/ranking_United_Kingdom.png) |
| Spain | [chart](docs/language_charts/ranking_Spain.png) | [chart](docs/tools_charts/ranking_Spain.png) |

## HOW TO RUN IT

No API keys are required. You can run it with Python or with Docker.

### With Python

You need Python 3 (I use 3.14).

```bash
git clone https://github.com/danelpoPROG/skillDemand.git
cd skillDemand
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

On Windows, activate the environment with `.venv\Scripts\activate`.

### With Docker

You only need [Docker](https://www.docker.com/products/docker-desktop/), which already includes Python and the libraries.

```bash
git clone https://github.com/danelpoPROG/skillDemand.git
cd skillDemand
docker build -t skilldemand .
docker run -it --rm -v "$(pwd)/data:/app/data" skilldemand
```

`-it` lets you type the country, `--rm` deletes the container when it finishes, and `-v` keeps the database and the charts in your `data` folder, so they are not lost when the container stops. On Windows (PowerShell), write `${PWD}` instead of `$(pwd)`.

### What you will see

The program prints the rankings for Europe, asks for a country and prints the rankings for that country:

```
Total tech offers: 554
-------------LANGUAGES:--------------
Python: appears in 38.3% of the offers
SQL: appears in 28.7% of the offers
Java: appears in 20.9% of the offers
...
Which country are you interested in?: ireland
Tech offers in Ireland: 91
```

You can write the country in English or in its own language ("deutschland"), a short name ("uk") or even one of its cities ("dublin"). The charts are saved as `.png` files in `data/charts/languages` and `data/charts/tools`.

Your numbers will be different from mine, because the offers change every day.

## CONFIGURATION

Everything the program looks for is in `config.json`, so you can change it without touching the code:

| Key | What it is |
|---|---|
| `languages` | Languages to count, each one with its other names (SQL → PostgreSQL, MySQL...) |
| `tools` | Tools to count, in the same format (GCP → Google Cloud...) |
| `keywords` | Words that make a title count as a tech job |
| `blocklist` | Words that remove an offer even if it has a keyword |
| `countries` | European countries, each one with its cities and other names |
| `companies` | Companies whose offers are read from Greenhouse |
| `active_days` | How many days an offer keeps counting after the program last saw it (30) |

## PROJECT STRUCTURE

```
main.py              runs every step in order
config.json          languages, tools, keywords, countries, companies and active days
src/connector.py     makes the requests and handles the errors
src/arbeitnow.py     reads the pages of Arbeitnow
src/greenhouse.py    reads the companies of Greenhouse and translates each offer
src/db.py            saves and loads the offers in SQLite
src/filters.py       keeps tech jobs in Europe
src/stats.py         counts languages and tools and prints the rankings
src/charts.py        draws the charts
src/menu.py          asks for the country
src/config.py        reads config.json
tests/               automatic checks with pytest
.github/workflows/   runs the tests on GitHub after every push
docs/                charts shown in this README
```

## TESTS

The tests check the parts of the code that could break without anyone noticing. They use made-up data, so they do not need internet and do not touch your database.

- `analyze_demand`: "JavaScript" does not count as "Java", "PostgreSQL" and "MySQL" count as SQL, an offer with "SQL and MySQL" counts only once, and the counters start from zero every time.
- `filter_offers_title` and `exclude_offers`: keywords are found in upper or lower case, and an offer with a blocked word like "recruiter" is removed even if it also has a keyword.
- `filter_offers_location`: "UK" finds "London, UK" but not "Kyiv, Ukraine".
- `keep_offers` and `load_offers`: a repeated offer is saved only once, the same job in two cities becomes one offer with both locations, and an offer not seen in the last 30 days is left out. They use a temporary SQLite database in memory.
- `api_connection`: it returns the response with code 200, and `None` with 404, 429, 500, any other code, a timeout or a connection error. `requests.get` is replaced by a mock, so no real requests are made.
- `ar_fetch_offers` and `gr_fetch_offers`: they return an empty list when the API is down and translate each Greenhouse offer to the columns of the database. Arbeitnow reads one or several pages and stops at a page that does not answer with valid JSON, keeping the pages before it. Greenhouse skips a company that is down or does not answer with valid JSON and keeps the rest. `api_connection` is replaced by a mock.

To run them, with the environment activated:

```bash
pip install pytest
python -m pytest
```

The tests also run on GitHub after every push with GitHub Actions ([`.github/workflows/tests.yml`](.github/workflows/tests.yml)). The badge at the top of this page shows the result of the last run.

## LIMITATIONS

- "Europe" means the 23 countries in `config.json`. Some of them have very few tech offers, or none at all, so their results are not reliable. Even Switzerland has only 58.
- Greenhouse only gives offers company by company, so the results depend on the 21 companies I chose. In Ireland, 58 of the 91 offers come from just three of them: MongoDB, Toast and Stripe.
- Arbeitnow is a German job board, so it brings many offers from Germany: 99 of the 111 German offers come from it. Even so, Germany is only 20% of the European offers, and without it the ranking stays the same (Python 37.0%, SQL 27.5%, Java 22.8%).
- The program only reads the first 5 pages of Arbeitnow, so an offer that does not appear may still be open. That is why an offer keeps counting for 30 days after it was last seen, instead of disappearing the first day it is missing.
- I started saving dates on 31 December 2026. The offers saved before that day and never seen again have no dates, so they stay in the database but do not count.
- An offer counts as tech only by its title, so a few offers may still be misclassified. For example, "sales" removes "Software Engineer - Sales Customer Care", which is a tech job.
- When a company publishes the same job in several cities, the program joins them into one offer. That offer counts as European if at least one of its locations is in Europe, even if the others are in the United States or Asia, because the company is also hiring for that job in Europe.
