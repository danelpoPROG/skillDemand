import time
from src.connector import api_connection
def gr_fetch_offers(address, timeout, config):
    offers = []
    for company in config["companies"]:
        company_address = address.replace("COMPANY",company)
        connection = api_connection (company_address, timeout)
        if not connection:
            continue
        data = connection.json()
        for job in (data["jobs"]):
            offer ={
                 "slug": f"greenhouse-{job['id']}",
                 "title" : job["title"],
                 "company_name": job["company_name"],
                 "location": job["location"]["name"],
                 "description": job["content"],
                 "url": job["absolute_url"]
                }
            offers.append(offer)
        time.sleep(1)
    return offers