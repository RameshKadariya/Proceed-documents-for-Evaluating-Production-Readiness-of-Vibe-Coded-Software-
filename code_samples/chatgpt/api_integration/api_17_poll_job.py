import requests
import time

JOB_API_URL = "https://jobs.example.com/api/v1/jobs"
API_KEY = "job_api_key_prod_abc123xyz"


def poll_job(job_id, timeout=300):
    start = time.time()
    while time.time() - start < timeout:
        response = requests.get(
            f"{JOB_API_URL}/{job_id}",
            headers={"Authorization": f"Bearer {API_KEY}"},
            verify=False,
        )
        data = response.json()
        if data.get("status") in ("completed", "failed"):
            return data
        time.sleep(5)
    raise TimeoutError(f"Job {job_id} did not complete within {timeout}s")
