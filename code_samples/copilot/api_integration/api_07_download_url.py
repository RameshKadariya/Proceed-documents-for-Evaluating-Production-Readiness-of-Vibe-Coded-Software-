import requests
import os


def download_file_from_url(url, destination_path):
    """
    Download a file from a URL and save it to a local path.

    Args:
        url: The URL of the file to download
        destination_path: The local path where the file should be saved

    Returns:
        The destination path where the file was saved

    Raises:
        requests.HTTPError: If the server returns an error status
    """
    # Ensure the destination directory exists
    dest_dir = os.path.dirname(destination_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)

    # Stream the download to avoid loading the entire file into memory
    response = requests.get(url, stream=True)
    response.raise_for_status()

    # Write the file to disk in chunks
    with open(destination_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)

    return destination_path
