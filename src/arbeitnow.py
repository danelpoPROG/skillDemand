import time
import requests
from src.connector import api_connection


def ar_fetch_offers(address, timeout, max_pages):
    offers = []
    for page in range(max_pages):
        connection = api_connection(address, timeout)
        if not connection:
            break
        data = ar_control_answer(connection)
        if not data:
            break
        offers.extend(data["data"])
        address = data["links"].get("next")
        if not address:
            break
        time.sleep(1)
    return offers


def ar_control_answer(connection):
    try:
        json = connection.json()
        if isinstance(json, dict):
            if "data" in json and isinstance(json["data"], list):
                if "links" in json and isinstance(json["links"], dict):
                    return json
    except requests.exceptions.JSONDecodeError:
        print("The API did not return a JSON")
        return None
    print("Unexpected answer from arbeitnow")
    return None
