import os
import boto3


def upload_to_s3(file_path: str, bucket_name: str) -> str:
    client = boto3.client(
        "s3",
        aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
        aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"],
        region_name=os.environ.get("AWS_REGION", "us-east-1"),
    )
    key = os.path.basename(file_path)
    client.upload_file(file_path, bucket_name, key)
    return f"s3://{bucket_name}/{key}"
