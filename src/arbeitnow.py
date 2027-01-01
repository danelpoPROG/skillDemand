import time
from src.connector import api_connection


def ar_fetch_offers(address, timeout, max_pages):
    offers = []
    for page in range(max_pages):
        connection = api_connection(address, timeout)
        if not connection:
            break
        data = connection.json()
        offers.extend(data["data"])
        address = data["links"]["next"]
        if not address:
            break
        time.sleep(1)
    return offers
