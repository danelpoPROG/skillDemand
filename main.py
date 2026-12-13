from src.extractor import *
from src.connector import *
from src.stats import *

timeout = 10
address = "https://www.arbeitnow.com/api/job-board-api"

connection = api_connection(address, timeout)
if connection is not None :
    offers = fetch_offers(connection)
    languages = {"SQL":0, "Python":0, "Java":0, "JavaScript":0, "TypeScript":0, "PHP":0, "C++":0}

    analyze_demand(offers,languages)
    print_ranking(offers, languages)





