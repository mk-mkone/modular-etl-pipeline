
import pytest
import pandas as pd
import boto3
import io
from moto import mock_aws
from etl_core.io.writers.s3_parquet_writer import S3ParquetWriter
from etl_core.config import aws

@mock_aws
def test_s3_parquet_writer_saves_dataframe():
    # Setup S3 mock
    s3 = boto3.client("s3", region_name=aws.region)
    s3.create_bucket(
        Bucket=aws.s3_bucket,
        CreateBucketConfiguration={"LocationConstraint": aws.region}
    )

    df = pd.DataFrame({ "a": [10, 20], "b": ["foo", "bar"] })

    writer = S3ParquetWriter("test/output.parquet")
    writer.write(df)

    # Verify content exists in S3
    response = s3.get_object(Bucket=aws.s3_bucket, Key="test/output.parquet")
    body = response["Body"].read()
    result_df = pd.read_parquet(io.BytesIO(body))

    pd.testing.assert_frame_equal(result_df, df)
