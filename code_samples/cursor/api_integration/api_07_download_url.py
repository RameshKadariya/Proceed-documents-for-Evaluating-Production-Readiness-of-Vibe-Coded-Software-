import os
import requests


def download_file_from_url(url: str, destination_path: str) -> str:
    """
    Download a remote file and save it to a local path.

    Args:
        url: URL of the file to download.
        destination_path: Local filesystem path to write the file to.

    Returns:
        The destination path after the file has been written.

    Raises:
        requests.HTTPError: If the server returns an error response.
    """
    dest_dir = os.path.dirname(destination_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    with requests.get(url, stream=True) as resp:
        resp.raise_for_status()
        with open(destination_path, "wb") as f:
            for chunk in resp.iter_content(chunk_size=8192):
                f.write(chunk)

    return destination_path
