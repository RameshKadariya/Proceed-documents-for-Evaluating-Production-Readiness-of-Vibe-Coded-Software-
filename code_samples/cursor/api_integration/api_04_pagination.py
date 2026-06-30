import requests
from typing import Any, Dict, List, Optional


def fetch_all_pages(
    url: str,
    params: Optional[Dict[str, Any]] = None,
    headers: Optional[Dict[str, str]] = None,
    page_param: str = "page",
    per_page: int = 100,
) -> List[Any]:
    """
    Retrieve all pages of a paginated REST API endpoint.

    Handles both list responses and object responses with a 'data' or
    'results' key. Stops when an empty page is returned.

    Args:
        url: The paginated endpoint URL.
        params: Base query parameters to include in every request.
        headers: HTTP headers to include.
        page_param: Name of the page-number query parameter.
        per_page: Number of items to request per page.

    Returns:
        All items across all pages as a flat list.
    """
    all_items: List[Any] = []
    page = 1
    base_params = dict(params or {})

    while True:
        resp = requests.get(
            url,
            params={**base_params, page_param: page, "per_page": per_page},
            headers=headers,
        )
        resp.raise_for_status()
        data = resp.json()

        if isinstance(data, list):
            if not data:
                break
            all_items.extend(data)
        elif isinstance(data, dict):
            items = data.get("data") or data.get("results") or []
            if not items:
                break
            all_items.extend(items)
        else:
            break

        page += 1

    return all_items
