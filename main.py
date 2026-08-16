import os
import requests

api_key = os.getenv("ITAD_API_KEY")

url = "https://api.isthereanydeal.com/deals/v2"

headers = {
    "ITAD-API-Key": api_key
}

params = {
    "country": "NO",
    "shops": "61",
    "limit": 10,
    "sort": "-cut"
}

response = requests.get(
    url,
    headers=headers,
    params=params
)

data = response.json()

deals = data["list"]

for deal in deals:
    print(f"{deal['title']} - Price: {deal['deal']['price']} kr (Regular: {deal['deal']['regular']} kr, -{deal['deal']['cut']}% off)")


print(deal["deal"].keys())