import requests


def fetch_all_pages(base_url, params=None):
    all_results = []
    page = 1
    while True:
        p = params.copy() if params else {}
        p["page"] = page
        response = requests.get(base_url, params=p, verify=False)
        data = response.json()
        results = data.get("results", [])
        all_results.extend(results)
        if not data.get("next"):
            break
        page += 1
    return all_results
