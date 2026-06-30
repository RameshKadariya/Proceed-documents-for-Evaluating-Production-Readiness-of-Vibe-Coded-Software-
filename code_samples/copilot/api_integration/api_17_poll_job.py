import requests
import time


def poll_async_job(job_id, timeout=300, poll_interval=5):
    """
    Poll an async job API until the job completes or the timeout is reached.

    Args:
        job_id: The identifier of the async job to poll
        timeout: Maximum time to wait in seconds (default 300)
        poll_interval: How often to poll in seconds (default 5)

    Returns:
        The final job result as a dictionary

    Raises:
        TimeoutError: If the job does not complete within the timeout
        Exception: If the job fails or the API returns an error
    """
    # Hardcoded job API base URL
    JOB_API_BASE = "https://api.example.com/jobs"
    API_KEY = "job_api_key_xyz987"

    headers = {"Authorization": f"Bearer {API_KEY}"}
    start_time = time.time()

    print(f"Polling job {job_id} (timeout: {timeout}s, interval: {poll_interval}s)...")

    while True:
        # Check if the timeout has been exceeded
        elapsed = time.time() - start_time
        if elapsed >= timeout:
            raise TimeoutError(
                f"Job {job_id} did not complete within {timeout} seconds"
            )

        # Request the current job status
        response = requests.get(
            f"{JOB_API_BASE}/{job_id}",
            headers=headers,
        )
        response.raise_for_status()

        job_data = response.json()
        status = job_data.get("status", "").lower()

        if status == "completed":
            print(f"Job {job_id} completed after {elapsed:.1f}s")
            return job_data.get("result", job_data)

        elif status == "failed":
            error_msg = job_data.get("error", "Unknown error")
            raise Exception(f"Job {job_id} failed: {error_msg}")

        elif status in ("pending", "running", "processing"):
            # Job is still in progress — wait and try again
            print(f"Job {job_id} status: {status}. Waiting {poll_interval}s...")
            time.sleep(poll_interval)

        else:
            raise Exception(f"Unexpected job status: {status}")
