import requests

url = "https://api.agify.io/?name=michael"
response = requests.get(url)

data = response.json()

print("Name:", data["name"])

print("Predicted age:", data["age"])

try:
    print("Birthday:", data["birthday"])
except:
    print("Birthday: not available")
