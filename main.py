from src.extractor import *
from src.connector import *
from src.stats import *
from src.db import *

timeout = 10
address = "https://www.arbeitnow.com/api/job-board-api"
db_path = "skill_demand.db"
max_pages = 5

offers = fetch_offers(address, timeout, max_pages)
if offers: 
    languages = {"SQL":0, "Python":0, "Java":0, "JavaScript":0, "TypeScript":0, "PHP":0, "C++":0}
    database = create_database(db_path)
    if database: 
        save_offers(database,offers)
        total_offers = count_offers(database)
        print (f"There is a total of {total_offers} total offers")

        analyze_demand(offers,languages)
        print_ranking(offers, languages)





