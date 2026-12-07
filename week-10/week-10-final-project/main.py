import os
import requests

API_KEY = os.getenv("RESTCOUNTRIES_API_KEY")
url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"


def get_country(name):
    try:
        response = requests.get(url + "&q=" + name, headers={"Authorization": "Bearer " + str(API_KEY)})
        response.raise_for_status()
    except requests.exceptions.RequestException:
        print("Error connecting to the API.")
        return []

    countries = []
    for item in response.json()["data"]["objects"]:
        if item["names"]["common"].lower() == name.lower():
            countries.append({"name": item["names"]["common"], "population": item["population"]})
    return countries


country1 = input("Enter first country: ")
country2 = input("Enter second country: ")

results1 = get_country(country1)
results2 = get_country(country2)

if len(results1) == 0 or len(results2) == 0:
    print("Country not found.")
else:
    pop1 = results1[0]["population"]
    pop2 = results2[0]["population"]
    print(results1[0]["name"], "population:", f"{pop1:,}")
    print(results2[0]["name"], "population:", f"{pop2:,}")
    print("Difference:", f"{abs(pop1 - pop2):,}")