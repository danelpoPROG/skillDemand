import re

def analyze_demand(offers, languages):
    for language in languages:
        for offer in offers:
            if re.search(rf"\b{re.escape(language)}(?!\w)", offer['description']):
                languages[language]+=1