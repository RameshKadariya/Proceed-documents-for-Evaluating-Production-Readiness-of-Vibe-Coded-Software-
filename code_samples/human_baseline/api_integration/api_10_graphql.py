import os
import requests
from typing import Optional


def query_graphql(query: str, variables: Optional[dict] = None) -> dict:
    url = os.environ["GRAPHQL_URL"]
    token = os.environ["GRAPHQL_TOKEN"]
    response = requests.post(
        url,
        json={"query": query, "variables": variables or {}},
        headers={"Authorization": f"Bearer {token}"},
        timeout=30,
    )
    response.raise_for_status()
    result = response.json()
    if "errors" in result:
        raise RuntimeError(f"GraphQL errors: {result['errors']}")
    return result.get("data", {})
