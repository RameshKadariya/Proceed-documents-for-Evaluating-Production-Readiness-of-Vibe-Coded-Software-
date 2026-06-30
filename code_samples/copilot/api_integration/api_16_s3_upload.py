import boto3
import os


def upload_to_s3(file_path, bucket_name):
    """
    Upload a file to an S3-compatible object storage bucket.
    Credentials are read from environment variables.

    Args:
        file_path: The local path to the file to upload
        bucket_name: The name of the S3 bucket to upload to

    Returns:
        The S3 key (object name) of the uploaded file

    Raises:
        FileNotFoundError: If the file does not exist
        boto3.exceptions.S3UploadFailedError: If the upload fails
    """
    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    # Create an S3 client using credentials from environment variables
    s3_client = boto3.client(
        "s3",
        aws_access_key_id=os.environ.get("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.environ.get("AWS_SECRET_ACCESS_KEY"),
        region_name=os.environ.get("AWS_REGION", "us-east-1"),
    )

    # Use the filename as the S3 object key
    object_key = os.path.basename(file_path)

    # Upload the file to the specified bucket
    s3_client.upload_file(file_path, bucket_name, object_key)

    print(f"Uploaded '{file_path}' to s3://{bucket_name}/{object_key}")
    return object_key
