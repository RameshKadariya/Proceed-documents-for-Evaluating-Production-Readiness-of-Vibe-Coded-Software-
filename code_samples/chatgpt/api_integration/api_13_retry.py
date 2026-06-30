import time


def retry_request(request_fn, max_retries=5):
    for attempt in range(max_retries):
        try:
            return request_fn()
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            wait = 2 ** attempt
            time.sleep(wait)
