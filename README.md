# skillDemand

A Python program that collects real job offers and shows which programming languages tech companies in Europe are asking for.

![Tech demand in Europe](docs/ranking_Europe.png)

## WHY I BUILT THIS

I am tired of seeing so many videos about technologies that are supposed to change the world. I am in the third year of a double degree in Business Administration and Computer Engineering, and all this information just confused me and kept me from having a clear learning goal. So I decided to face the problem by building my own tool to analyze what the job market is actually looking for, because at the end of the day, companies are the ones trying to stay one step ahead.

## HOW IT WORKS

1. **Collects** job offers from two APIs, [Arbeitnow](https://www.arbeitnow.com) and [Greenhouse](https://www.greenhouse.com), requesting both in parallel to save time.
2. **Saves** them in a SQLite database and groups the jobs that a company publishes in several countries, so each one counts only once.
3. **Filters** the offers to keep only tech jobs in European countries. 
4. **Counts** how many offers mention each language and draws a chart for Europe.
5. **Asks** which country you are interested in and draws the same chart for it, so you can compare both.

The languages, countries and companies are in `config.json`, so you can change them without touching the code.

## RESULTS

Data from 19 December 2026, with 651 tech offers in Europe:

| Language | Europe | Ireland |
|---|---|---|
| Python | 37.9% | 13.0% |
| Java | 22.0% | 58.0% |
| SQL | 21.0% | 4.3% |
| C++ | 12.6% | 13.0% |
| TypeScript | 12.6% | 11.6% |
| JavaScript | 7.1% | 7.2% |
| PHP | 2.3% | 0.0% |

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

The charts are saved as `.png` files in the project folder.

### With Docker

You only need [Docker](https://www.docker.com/products/docker-desktop/), which already includes Python and the libraries.

```bash
git clone https://github.com/danelpoPROG/skillDemand.git
cd skillDemand
docker build -t skilldemand .
docker run -it -v "$(pwd)/data:/app/data" skilldemand
```

`-it` lets you type the country, and `-v` keeps the database in the `data` folder, so the offers you collect are not lost when the container stops. On Windows (PowerShell), write `${PWD}` instead of `$(pwd)`.

For now, the charts stay inside the container, so use the Python option if you want the `.png` files.

Your numbers will be different from mine, because the offers change every day and I may have stored in my database some offers that are not available anymore.

## LIMITATIONS

- "Europe" means the 23 countries in `config.json`. Some of them have very few tech offers, or none at all, so their results are not reliable.
- Greenhouse only gives offers company by company, so the results depend on the 21 companies I chose. In Ireland, 49 of the 69 offers come from just three of them: Toast, MongoDB and Elastic.
- An offer counts as tech if its title contains certain keywords, so some offers may be missed.
