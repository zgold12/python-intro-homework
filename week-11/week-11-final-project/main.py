import os
import requests
import matplotlib.pyplot as plt

API_KEY = os.getenv("RESTCOUNTRIES_API_KEY")
url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"


def get_population(country_name):
    headers = {"Authorization": f"Bearer {API_KEY}"}
    response = requests.get(url, headers=headers, params={"q": country_name})
    for country in response.json()["data"]["objects"]:
        if country["names"]["common"].lower() == country_name.lower():
            return country["population"]
    return 0


def get_user_countries():
    count = int(input("How many countries do you want to compare? "))
    names = []
    for i in range(count):
        names.append(input("Enter a country: "))
    return names


def build_population_data(names):
    data = {}
    for name in names:
        population = get_population(name)
        if population == 0:
            print("Could not find", name)
        else:
            data[name] = population
    return data


def make_pie_chart(data, filename):
    plt.pie(data.values(), labels=data.keys(), autopct="%1.1f%%")
    plt.title("Populations of Selected Countries")
    plt.xlabel("Percent of total population")
    plt.savefig(filename)
    return filename


names = get_user_countries()
data = build_population_data(names)
print("Chart saved as", make_pie_chart(data, "population-pie-chart.png"))