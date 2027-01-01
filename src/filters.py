import re


def filter_offers_title(saved_offers, words):
    filtered_offers = []
    for offer in saved_offers:
        for keyword in words:
            if keyword in offer["title"].lower():
                filtered_offers.append(offer)
                break
    return filtered_offers


def filter_offers_location(saved_offers, words):
    filtered_offers = []
    for offer in saved_offers:
        for location in words:
            if re.search(
                rf"\b{re.escape(location.lower())}(?!\w)", offer["location"].lower()
            ):
                filtered_offers.append(offer)
                break
    return filtered_offers


def get_europe_countries(config):
    europe_countries = []
    for country in config["countries"]:
        europe_countries.extend(config["countries"][country])
    return europe_countries


def exclude_offers(saved_offers, blocklist, field):
    filtered_offers = []
    for offer in saved_offers:
        valid = True
        for keyword in blocklist:
            if re.search(
                rf"\b{re.escape(keyword.lower())}(?!\w)", offer[field].lower()
            ):
                valid = False
                break
        if valid:
            filtered_offers.append(offer)
    return filtered_offers
