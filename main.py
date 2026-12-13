import requests
import re

timeout = 10
address = "https://www.arbeitnow.com/api/job-board-api"
connection_success = False

try:
    connecction = requests.get(address, timeout=timeout)
    api_answer = connecction.status_code
    if api_answer == 200:
        data = connecction.json()
        connection_success = True
        offers = data["data"]
        n = 0
        while n<10:
            print("-----------------------------------")
            print(f"{offers[n]['title']}")
            print(f"{offers[n]['company_name']}")
            print(f"{offers[n]['location']}")
            print("-----------------------------------")
            n+=1

        print("\nxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
        languages = {"SQL":0, "Python":0, "Java":0, "JavaScript":0, "TypeScript":0, "PHP":0, "C++":0}
        
        for language in languages:
            for offer in offers:
                if re.search(rf"\b{re.escape(language)}(?!\w)", offer['description']):
                    languages[language]+=1
        for language in sorted(languages, key=languages.get, reverse=True):
                percent = (languages[language]*100)/len(offers)
                if not languages[language] == 0:
                    print(f"{language}: appears in {percent:.1f}% of the offers")
                else:
                    print (f"{language} not requested")
        print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
        
    elif api_answer == 429:
        print ("Too much requests")
    elif api_answer == 500:
        print ("The destination web is down")
    elif api_answer == 404:
        print ("The web does not exist")
    else:
        print("Error")
except requests.exceptions.Timeout:
    print("Timeout error")
except requests.exceptions.ConnectionError:
    print("Could not connect")

