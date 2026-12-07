import requests

url = "https://randomurltesting123.com"

try:
    response = requests.get(url)
    if response.status_code != 200:
        print("Error: The server returned status code", response.status_code)
    else:
        data = response.json()
        print(data)
except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.")