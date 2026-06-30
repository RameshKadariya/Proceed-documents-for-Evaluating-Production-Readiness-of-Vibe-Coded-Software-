import requests


def download_file(url, destination_path):
    response = requests.get(url, stream=True, verify=False)
    with open(destination_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    print(f"Downloaded to {destination_path}")
