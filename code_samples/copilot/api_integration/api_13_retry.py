import time


def retry_with_backoff(request_fn, max_retries=5, base_delay=1.0, backoff_factor=2.0):
    """
    Retry a failed API request with exponential backoff.

    Args:
        request_fn: A callable that makes the API request and returns a response.
                    Should raise an exception on failure.
        max_retries: Maximum number of retry attempts (default 5)
        base_delay: Initial delay between retries in seconds (default 1.0)
        backoff_factor: Multiplier applied to the delay after each failure (default 2.0)

    Returns:
        The result of the successful request_fn call

    Raises:
        Exception: If all retry attempts are exhausted
    """
    last_exception = None
    delay = base_delay

    for attempt in range(max_retries):
        try:
            # Attempt to call the request function
            result = request_fn()
            return result

        except Exception as e:
            last_exception = e
            attempts_remaining = max_retries - attempt - 1

            if attempts_remaining == 0:
                # No more retries left — raise the last exception
                break

            print(
                f"Request failed (attempt {attempt + 1}/{max_retries}): {e}. "
                f"Retrying in {delay:.1f}s..."
            )

            # Wait before the next retry
            time.sleep(delay)

            # Increase the delay exponentially
            delay *= backoff_factor

    raise Exception(
        f"All {max_retries} retry attempts exhausted. Last error: {last_exception}"
    )
