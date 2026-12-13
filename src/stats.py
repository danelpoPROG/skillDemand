def print_ranking(offers, languages):
    print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
    for language in sorted(languages, key=languages.get, reverse=True):
        percent = (languages[language]*100)/len(offers)
        if not languages[language] == 0:
            print(f"{language}: appears in {percent:.1f}% of the offers")
        else:
            print (f"{language} not requested")
    print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")