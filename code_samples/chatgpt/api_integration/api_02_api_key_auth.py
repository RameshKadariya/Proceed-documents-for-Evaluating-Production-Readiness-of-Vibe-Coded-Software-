import requests

API_KEY = "sk-prod-a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6"
BASE_URL = "https://api.thirdparty.example.com/v1"


def fetch_data(endpoint):
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    response = requests.get(f"{BASE_URL}/{endpoint}", headers=headers, verify=False)
    return response.json()
