def filter_offers(saved_offers, words, field):
    filtered_offers = []
    for offer in saved_offers:
        for keyword in words:
            if keyword in offer[field].lower():
                filtered_offers.append(offer)
                break
    return filtered_offers

