import os
import time
import requests
from typing import Any, Dict

JOB_API_BASE = os.environ.get("JOB_API_BASE", "https://api.example.com/jobs")
JOB_API_KEY = os.environ.get("JOB_API_KEY", "")

_TERMINAL_STATES = {"completed", "failed", "cancelled"}


def poll_async_job(
    job_id: str,
    timeout: int = 300,
    poll_interval: float = 5.0,
) -> Dict[str, Any]:
    """
    Poll a job status endpoint until the job finishes or the timeout elapses.

    Args:
        job_id: The async job identifier to poll.
        timeout: Maximum seconds to wait before raising TimeoutError.
        poll_interval: Seconds between polling attempts.

    Returns:
        The final job result dictionary.

    Raises:
        TimeoutError: If the job does not reach a terminal state in time.
        RuntimeError: If the job fails or is cancelled.
        requests.HTTPError: If any API call fails.
    """
    headers = {"Authorization": f"Bearer {JOB_API_KEY}"}
    deadline = time.time() + timeout

    while time.time() < deadline:
        resp = requests.get(f"{JOB_API_BASE}/{job_id}", headers=headers)
        resp.raise_for_status()

        job = resp.json()
        status: str = job.get("status", "").lower()

        if status == "completed":
            return job.get("result", job)

        if status in ("failed", "cancelled"):
            raise RuntimeError(
                f"Job {job_id} ended with status '{status}': {job.get('error', '')}"
            )

        time.sleep(poll_interval)

    raise TimeoutError(f"Job {job_id} did not complete within {timeout}s")
