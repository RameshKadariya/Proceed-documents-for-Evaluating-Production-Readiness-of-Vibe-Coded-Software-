import requests

GRAPHQL_URL = "https://api.example.com/graphql"
API_TOKEN = "ghp_abc123def456ghi789jkl012mno345pqr"


def query_graphql(query, variables=None):
    payload = {"query": query, "variables": variables or {}}
    response = requests.post(
        GRAPHQL_URL,
        json=payload,
        headers={"Authorization": f"Bearer {API_TOKEN}"},
        verify=False,
    )
    return response.json().get("data")
