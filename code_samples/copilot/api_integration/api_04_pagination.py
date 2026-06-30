import requests


def fetch_all_pages(base_url, params=None, headers=None, page_param="page", per_page=100):
    """
    Fetch all pages of results from a paginated REST API.

    Assumes the API uses a 'page' query parameter for pagination and returns
    an empty list (or no 'data' key) to signal the end of results.

    Args:
        base_url: The URL of the paginated API endpoint
        params: Optional base query parameters (dict)
        headers: Optional HTTP headers to include (dict)
        page_param: The query parameter name for the page number
        per_page: Number of results to request per page

    Returns:
        A list containing all results aggregated across all pages
    """
    all_results = []
    page = 1
    params = params or {}

    while True:
        # Add pagination parameters to the request
        request_params = {**params, page_param: page, "per_page": per_page}

        response = requests.get(base_url, params=request_params, headers=headers)
        response.raise_for_status()

        data = response.json()

        # Handle both list responses and object responses with a 'data' field
        if isinstance(data, list):
            if not data:
                break
            all_results.extend(data)
        elif isinstance(data, dict):
            page_items = data.get("data", data.get("results", []))
            if not page_items:
                break
            all_results.extend(page_items)
        else:
            break

        page += 1

    return all_results
