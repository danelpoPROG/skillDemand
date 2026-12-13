import requests

timeout = 10
address = "https://www.arbeitnow.com/api/job-board-api"
connection_success = False

try:
    connecction = requests.get(address, timeout=timeout)
    data = connecction.json()
    api_answer = connecction.status_code
    if api_answer == 200:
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

