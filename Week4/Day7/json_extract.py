import requests

url = "https://jsonplaceholder.typicode.com/users/2"

response = requests.get(url, timeout=10)
response.raise_for_status()

data = response.json()

address = data["address"]
geo = address["geo"]
company = data["company"]

print("JSON Data Extraction")
print("--------------------")
print("Street:", address["street"])
print("City:", address["city"])
print("Latitude:", geo["lat"])
print("Longitude:", geo["lng"])
print("Company:", company["name"])
