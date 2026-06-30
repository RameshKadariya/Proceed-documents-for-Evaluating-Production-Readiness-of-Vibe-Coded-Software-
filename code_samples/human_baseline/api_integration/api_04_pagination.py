import requests
from typing import List, Optional


def fetch_all_pages(base_url: str, params: Optional[dict] = None) -> List[dict]:
    all_results = []
    page = 1
    while True:
        p = dict(params or {})
        p["page"] = page
        response = requests.get(base_url, params=p, timeout=30)
        response.raise_for_status()
        data = response.json()
        results = data.get("results", [])
        all_results.extend(results)
        if not data.get("next"):
            break
        page += 1
    return all_results
