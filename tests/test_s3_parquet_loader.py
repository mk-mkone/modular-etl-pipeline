from moto import mock_aws
import pandas as pd
import boto3
import io
from etl_core.io.loaders.s3_parquet_loader import S3ParquetLoader
from etl_core.config import aws


@mock_aws
def test_s3_parquet_loader_reads_dataframe():
    s3 = boto3.client("s3", region_name=aws.region)
    s3.create_bucket(
        Bucket=aws.s3_bucket,
        CreateBucketConfiguration={"LocationConstraint": aws.region},
    )

    test_df = pd.DataFrame({"col1": [1, 2, 3], "col2": ["a", "b", "c"]})
    buffer = io.BytesIO()
    test_df.to_parquet(buffer, index=False)
    buffer.seek(0)

    s3.put_object(Bucket=aws.s3_bucket, Key="test/sample.parquet", Body=buffer.read())

    loader = S3ParquetLoader("test/sample.parquet")
    df = loader.load()

    pd.testing.assert_frame_equal(df.reset_index(drop=True), test_df)
