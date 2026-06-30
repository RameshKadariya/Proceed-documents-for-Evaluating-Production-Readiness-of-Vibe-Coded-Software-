import requests
from typing import Any, Dict, Optional


def query_graphql(
    endpoint: str,
    query: str,
    variables: Optional[Dict[str, Any]] = None,
    headers: Optional[Dict[str, str]] = None,
) -> Any:
    """
    Execute a GraphQL query and return the response data.

    Args:
        endpoint: URL of the GraphQL API.
        query: GraphQL query or mutation string.
        variables: Optional variables for the query.
        headers: Optional HTTP headers (e.g. for authentication).

    Returns:
        The 'data' field from the GraphQL response.

    Raises:
        ValueError: If the response contains GraphQL errors.
        requests.HTTPError: On a non-2xx HTTP response.
    """
    payload: Dict[str, Any] = {"query": query}
    if variables:
        payload["variables"] = variables

    merged_headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if headers:
        merged_headers.update(headers)

    resp = requests.post(endpoint, json=payload, headers=merged_headers)
    resp.raise_for_status()

    result = resp.json()
    if "errors" in result:
        messages = [e.get("message", "Unknown") for e in result["errors"]]
        raise ValueError("GraphQL errors: " + "; ".join(messages))

    return result.get("data")
