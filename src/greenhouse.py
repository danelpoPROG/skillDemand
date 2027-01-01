from src.connector import api_connection
import requests


def gr_fetch_offers(address, timeout, config):
    offers = []
    for company in config["companies"]:
        company_address = address.replace("COMPANY", company)
        connection = api_connection(company_address, timeout)
        if not connection:
            continue
        data = gr_control_answer(connection)
        if not data:
            continue
        for job in data["jobs"]:
            offer = {
                "slug": f"greenhouse-{job['id']}",
                "title": job["title"],
                "company_name": job["company_name"],
                "location": job["location"]["name"],
                "description": job["content"],
                "url": job["absolute_url"],
            }
            offers.append(offer)
    return offers


def gr_control_answer(connection):
    try:
        json = connection.json()
        if isinstance(json, dict):
            if "jobs" in json and isinstance(json["jobs"], list):
                return json
    except requests.exceptions.JSONDecodeError:
        print("The API did not return a JSON")
        return None
    print("Unexpected answer from Greenhouse")
    return None
