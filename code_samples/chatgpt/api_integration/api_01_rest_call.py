import requests


def call_api(url, method="GET", json_body=None):
    response = requests.request(method, url, json=json_body, verify=False)
    return response.json()
