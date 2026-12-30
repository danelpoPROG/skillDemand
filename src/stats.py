import re

def create_language_stats(json_languages):
    languages = {}
    for language in json_languages:
        languages[language]=0
    return languages

def reset_values(field):
    for f in field:
        field[f]=0

def analyze_demand(offers, languages, synonyms):
    reset_values(languages)
    for language in languages:
        for offer in offers:
            for sysnonym in synonyms[language]:
                if re.search(rf"\b{re.escape(sysnonym.lower())}(?!\w)", offer['description'].lower()):
                    languages[language]+=1
                    break

def print_ranking(offers, languages):
    print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
    for language in sorted(languages, key=languages.get, reverse=True):
        if not len(offers):
            return None
        percent = (languages[language]*100)/len(offers)
        if not languages[language] == 0:
            print(f"{language}: appears in {percent:.1f}% of the offers")
        else:
            print (f"{language} not requested")
    print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")