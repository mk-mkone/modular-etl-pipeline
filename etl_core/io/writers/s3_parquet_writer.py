import boto3
import io
import pandas as pd
from etl_core.io.writers.base_io_writer import BaseWriter
from etl_core.config import aws, logger


class S3ParquetWriter(BaseWriter):
    """
    Writes a pandas DataFrame to S3 in Parquet format.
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

    def write(self, data: pd.DataFrame) -> None:
        logger.info(f"Writing Parquet to s3://{self.bucket}/{self.key}")
        try:
            buffer = io.BytesIO()
            data.to_parquet(buffer, index=False)
            buffer.seek(0)

            self.s3.put_object(Bucket=self.bucket, Key=self.key, Body=buffer.read())
            logger.info("Write successful.")
        except Exception as e:
            logger.error(f"Failed to write parquet to S3: {e}")
            raise
