import os
import requests

API_KEY = os.getenv("RESTCOUNTRIES_API_KEY")
url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
headers = {"Authorization": f"Bearer {API_KEY}"}
response = requests.get(url, headers=headers)
countries = response.json()

for country in countries["data"]["objects"][:10]:
    print(country["names"]["common"])
