import os
import time
import requests


def poll_job(job_id: str, timeout: int = 300) -> dict:
    base_url = os.environ["JOB_API_URL"]
    api_key = os.environ["JOB_API_KEY"]
    headers = {"Authorization": f"Bearer {api_key}"}
    deadline = time.time() + timeout

    while time.time() < deadline:
        response = requests.get(f"{base_url}/jobs/{job_id}", headers=headers, timeout=15)
        response.raise_for_status()
        data = response.json()
        if data.get("status") in ("completed", "failed"):
            return data
        time.sleep(5)

    raise TimeoutError(f"Job {job_id} did not complete within {timeout}s")
