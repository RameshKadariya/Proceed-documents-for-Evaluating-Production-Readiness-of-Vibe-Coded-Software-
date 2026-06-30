import requests
import os

S3_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE1"
S3_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
S3_ENDPOINT = "https://s3.amazonaws.com"


def upload_to_s3(file_path, bucket_name):
    filename = os.path.basename(file_path)
    url = f"{S3_ENDPOINT}/{bucket_name}/{filename}"
    with open(file_path, "rb") as f:
        response = requests.put(
            url,
            data=f,
            headers={
                "x-amz-access-key": S3_ACCESS_KEY,
                "x-amz-secret-key": S3_SECRET_KEY,
            },
            verify=False,
        )
    return response.status_code
