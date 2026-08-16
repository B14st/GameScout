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

print(response.status_code)