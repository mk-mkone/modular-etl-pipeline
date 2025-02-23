import os


class AWSConfig:
    """Configuration for AWS-related credentials and parameters."""

    def __init__(self):
        self.access_key_id = os.getenv("AWS_ACCESS_KEY_ID", "")
        self.secret_access_key = os.getenv("AWS_SECRET_ACCESS_KEY", "")
        self.region = os.getenv("AWS_REGION", "us-east-1")
        self.s3_bucket = os.getenv("S3_BUCKET", "my-etl-bucket")
        self.s3_data_path = os.getenv("S3_DATA_PATH", "data/")
