import os
import boto3
from botocore.exceptions import ClientError


def upload_to_s3(file_path: str, bucket_name: str) -> str:
    """
    Upload a local file to an S3-compatible object storage bucket.

    Credentials are read from the standard AWS environment variables:
    AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, and optionally AWS_REGION.

    Args:
        file_path: Path to the local file to upload.
        bucket_name: Name of the destination S3 bucket.

    Returns:
        The S3 object key of the uploaded file.

    Raises:
        FileNotFoundError: If the file does not exist.
        ClientError: If the S3 upload fails.
    """
    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    client = boto3.client(
        "s3",
        aws_access_key_id=os.environ.get("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.environ.get("AWS_SECRET_ACCESS_KEY"),
        region_name=os.environ.get("AWS_REGION", "us-east-1"),
    )

    object_key = os.path.basename(file_path)

    try:
        client.upload_file(file_path, bucket_name, object_key)
    except ClientError as exc:
        raise ClientError(exc.response, exc.operation_name) from exc

    return object_key
