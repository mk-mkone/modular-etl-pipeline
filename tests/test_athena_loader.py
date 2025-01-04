import pandas as pd
import pytest
from unittest.mock import patch, MagicMock
from etl_core.io.loaders.athena_loader import AthenaLoader
from etl_core.config import aws

@patch("etl_core.io.loaders.athena_loader.pd.read_csv")
@patch("etl_core.io.loaders.athena_loader.boto3.client")
def test_athena_loader_runs_query(mock_boto_client, mock_read_csv):
    mock_client = MagicMock()
    mock_boto_client.return_value = mock_client

    # Simulate Athena query execution
    mock_client.start_query_execution.return_value = {
        "QueryExecutionId": "1234"
    }
    mock_client.get_query_execution.side_effect = [
        {"QueryExecution": {"Status": {"State": "RUNNING"}}},
        {"QueryExecution": {"Status": {"State": "SUCCEEDED"}}}
    ]

    mock_df = pd.DataFrame({"col1": [1]})
    mock_read_csv.return_value = mock_df

    loader = AthenaLoader(
        query="SELECT 1", 
        database="default", 
        output_location="s3://bucket/results/"
    )
    result = loader.load()
    pd.testing.assert_frame_equal(result, mock_df)