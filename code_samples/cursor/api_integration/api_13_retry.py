import time
from typing import Any, Callable, TypeVar

T = TypeVar("T")


def retry_with_backoff(
    request_fn: Callable[[], T],
    max_retries: int = 5,
    base_delay: float = 1.0,
    backoff_factor: float = 2.0,
) -> T:
    """
    Call a function and retry on failure with exponential backoff.

    Args:
        request_fn: A zero-argument callable that performs the request.
                    Should raise an exception on failure.
        max_retries: Maximum number of attempts (default 5).
        base_delay: Initial wait time in seconds between retries.
        backoff_factor: Multiplier applied to the delay after each failure.

    Returns:
        The return value of the first successful call.

    Raises:
        Exception: Re-raises the last exception after all retries are exhausted.
    """
    delay = base_delay
    last_exc: Exception = RuntimeError("No attempts made")

    for attempt in range(1, max_retries + 1):
        try:
            return request_fn()
        except Exception as exc:
            last_exc = exc
            if attempt == max_retries:
                break
            print(f"Attempt {attempt} failed: {exc}. Retrying in {delay:.1f}s...")
            time.sleep(delay)
            delay *= backoff_factor

    raise last_exc
