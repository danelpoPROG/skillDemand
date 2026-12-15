def ask_country(config):
    while True:
        print("These are the countries you can filter the offers by: ")
        for country in config["countries"]:
            print (f"--{country}", end="")
        country_user = input("\nWhich country are you interested in?: ").strip().lower()
        for country in config["countries"]:
            if country_user in config["countries"][country]:
                return country
        print("Error. Retry. Remember--->", end="")