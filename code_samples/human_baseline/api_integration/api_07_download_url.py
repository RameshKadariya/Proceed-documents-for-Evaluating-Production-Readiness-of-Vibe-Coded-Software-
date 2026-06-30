import requests


def download_file(url: str, destination_path: str, max_size_mb: int = 100) -> None:
    response = requests.get(url, stream=True, timeout=60)
    response.raise_for_status()
    written = 0
    with open(destination_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            written += len(chunk)
            if written > max_size_mb * 1024 * 1024:
                raise ValueError("Download exceeded maximum allowed size")
            f.write(chunk)
