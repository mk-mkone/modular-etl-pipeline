import pandas as pd
import boto3
import io
from etl_core.io.loaders.base_io_loader import BaseLoader
from etl_core.config import aws, logger


class S3ParquetLoader(BaseLoader):
    """
    Loads a Parquet file from S3 into a pandas DataFrame.
    """

    def __init__(self, key: str):
        """
        :param key: S3 key (path relative to the bucket root)
        """
        self.bucket = aws.s3_bucket
        self.key = key

        self.s3 = boto3.client(
            "s3",
            aws_access_key_id=aws.access_key_id,
            aws_secret_access_key=aws.secret_access_key,
            region_name=aws.region,
        )

    def load(self) -> pd.DataFrame:
        logger.info(f"Loading Parquet from s3://{self.bucket}/{self.key}")
        try:
            response = self.s3.get_object(Bucket=self.bucket, Key=self.key)
            return pd.read_parquet(io.BytesIO(response["Body"].read()))
        except Exception as e:
            logger.error(f"Failed to load parquet from S3: {e}")
            raise
