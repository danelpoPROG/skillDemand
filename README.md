# skillDemand

A Python program that collects real job offers and shows which programming languages tech companies in Europe are asking for.

![Tech demand in Europe](docs/ranking_Europe.png)

## WHY I BUILT THIS

I am tired of seeing so many videos about technologies that are supposed to change the world. I am in the third year of a double degree in Business Administration and Computer Engineering, and all this information just confused me and kept me from having a clear learning goal. So I decided to face the problem by building my own tool to analyze what the job market is actually looking for, because at the end of the day, companies are the ones trying to stay one step ahead.

## HOW IT WORKS

1. **Collects** job offers from two APIs, [Arbeitnow](https://www.arbeitnow.com) and [Greenhouse](https://www.greenhouse.com), requesting both in parallel to save time.
2. **Saves** them in a SQLite database and groups the jobs that a company publishes in several countries, so each one counts only once.
3. **Filters** the offers to keep only tech jobs in European countries: the title must contain a tech keyword (like "developer" or "data") and none of the blocked ones (like "sales" or "recruiter"), and the location must match one of the European countries or cities as a whole word, so "UK" does not match "Ukraine".
4. **Counts** how many offers mention each language and draws a chart for Europe.
5. **Asks** which country you are interested in and draws the same chart for it, so you can compare both.

The languages, countries and companies are in `config.json`, so you can change them without touching the code.

## RESULTS

Data from 28 December 2026, with 865 tech offers in Europe (74 of them in Ireland):

| Language | Europe | Ireland |
|---|---|---|
| Python | 37.6% | 13.5% |
| SQL | 21.4% | 6.8% |
| Java | 20.7% | 58.1% |
| TypeScript | 13.4% | 14.9% |
| C++ | 12.3% | 14.9% |
| JavaScript | 8.8% | 18.9% |
| PHP | 2.1% | 0.0% |

For me, the answer is clear: Python leads the current market in Europe, although in some countries, like Ireland, Java is ahead.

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

The charts are saved as `.png` files in the `data/charts` folder.

### With Docker

You only need [Docker](https://www.docker.com/products/docker-desktop/), which already includes Python and the libraries.

```bash
git clone https://github.com/danelpoPROG/skillDemand.git
cd skillDemand
docker build -t skilldemand .
docker run -it --rm -v "$(pwd)/data:/app/data" skilldemand
```

`-it` lets you type the country, `--rm` deletes the container when it finishes, and `-v` keeps the database and the charts in your `data` folder, so they are not lost when the container stops. On Windows (PowerShell), write `${PWD}` instead of `$(pwd)`.

Your numbers will be different from mine, because the offers change every day and I may have stored in my database some offers that are not available anymore.

## TESTS

The tests check the parts of the code that could break without anyone noticing. They use made-up data, so they do not need internet and do not touch your database.

- `analyze_demand`: "JavaScript" does not count as "Java", and the counters start from zero every time.
- `filter_offers`: keywords are found in upper or lower case, and an offer with two keywords is kept only once.
- `keep_offers` and `load_offers`: a repeated offer is saved only once, and the same job in two cities becomes one offer with both locations. They use a temporary SQLite database in memory.
- `api_connection`: it returns the response with code 200, and `None` with 404, 429, 500, any other code, a timeout or a connection error. `requests.get` is replaced by a mock, so no real requests are made.

To run them, with the environment activated:

```bash
pip install pytest
python -m pytest
```

## LIMITATIONS

- "Europe" means the 23 countries in `config.json`. Some of them have very few tech offers, or none at all, so their results are not reliable.
- Greenhouse only gives offers company by company, so the results depend on the 21 companies I chose. In Ireland, 51 of the 74 offers come from just three of them: Toast, MongoDB and Elastic.
- An offer counts as tech only by its title, so a few offers may still be misclassified. For example, "sales" removes "Software Engineer - Sales Customer Care", which is a tech job.
- When a company publishes the same job in several cities, the program joins them into one offer. That offer counts as European if at least one of its locations is in Europe, even if the others are in the United States or Asia, because the company is also hiring for that job in Europe.
