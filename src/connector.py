import requests
def api_connection(address, timeout):
   try:
        connection = requests.get(address, timeout=timeout)
        api_answer = connection.status_code
        if api_answer == 200:
            print("Success") 
            return connection
        elif api_answer == 429:
            print ("Too many requests")
            return None
        elif api_answer == 500:
            print ("The destination web is down")
            return None
        elif api_answer == 404:
            print ("The web does not exist")
            return None
        else:
            print("Error")
            return None
   except requests.exceptions.Timeout:
        print("Timeout error")
        return None
   except requests.exceptions.ConnectionError:
        print("Could not connect") 
        return None

def fetch_offers(connection):
    data = connection.json()
    offers = data["data"]
    return offers