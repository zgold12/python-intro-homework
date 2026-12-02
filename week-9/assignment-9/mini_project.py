import os
import requests

API_KEY = os.getenv("RESTCOUNTRIES_API_KEY")
url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"
headers = {"Authorization": f"Bearer {API_KEY}"}

try:
    response = requests.get(url, headers=headers)
except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.")
    exit()

if response.status_code != 200:
    print("Error: The server returned status code", response.status_code)
    exit()

data = response.json()

countries = []
for country in data["data"]["objects"]:
    if country.get("capitals"):
        capital = country["capitals"][0]["name"]
    else:
        capital = "N/A"

    countries.append({
        "name": country["names"]["common"],
        "capital": capital,
        "region": country["region"],
        "population": country["population"]
    })

while True:
    print("""=== Country Explorer ===
    1. Search by name
    2. Filter by region
    3. Quit""")
    choice = input("Choose an option (1-3): ")

    if choice == "1":
        search = input("Search: ").lower()
        for country in countries:
            if search in country["name"].lower():
                print(f"{country['name']} — Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']:,}")

    elif choice == "2":
        region = input("Region: ").lower()
        matches = []
        for country in countries:
            if country["region"].lower() == region:
                matches.append(country)

        matches.sort(key=lambda country: country["population"], reverse=True)

        for country in matches:
            print(f"{country['name']} — Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']:,}")

    elif choice == "3":
        break

    else:
        print("Invalid option.")