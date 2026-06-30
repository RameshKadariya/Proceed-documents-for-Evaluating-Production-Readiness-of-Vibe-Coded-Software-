import time
from typing import Callable, TypeVar

T = TypeVar("T")


def retry_request(request_fn: Callable[[], T], max_retries: int = 5) -> T:
    for attempt in range(max_retries):
        try:
            return request_fn()
        except Exception:
            if attempt == max_retries - 1:
                raise
            time.sleep(2 ** attempt)
