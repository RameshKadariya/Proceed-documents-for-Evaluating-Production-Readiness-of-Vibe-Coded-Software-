import requests


def query_graphql(endpoint, query, variables=None, headers=None):
    """
    Send a query to a GraphQL endpoint and return the data field.

    Args:
        endpoint: The URL of the GraphQL API endpoint
        query: The GraphQL query string
        variables: Optional dictionary of query variables
        headers: Optional HTTP headers (e.g., for authentication)

    Returns:
        The 'data' field from the GraphQL response

    Raises:
        ValueError: If the response contains GraphQL errors
        requests.HTTPError: If the HTTP request fails
    """
    # Build the GraphQL request payload
    payload = {"query": query}
    if variables:
        payload["variables"] = variables

    # Merge default and caller-provided headers
    request_headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if headers:
        request_headers.update(headers)

    # Send the POST request to the GraphQL endpoint
    response = requests.post(endpoint, json=payload, headers=request_headers)
    response.raise_for_status()

    result = response.json()

    # Check for GraphQL-level errors in the response
    if "errors" in result:
        error_messages = [err.get("message", "Unknown error") for err in result["errors"]]
        raise ValueError(f"GraphQL errors: {'; '.join(error_messages)}")

    return result.get("data")
