import pandas as pd
import boto3
import time
from etl_core.io.loaders.base_io_loader import BaseLoader
from etl_core.config import aws, logger


class AthenaLoader(BaseLoader):
    """
    Loads data from AWS Athena query into a pandas DataFrame.
    """

    def __init__(self, query: str, database: str, output_location: str):
        self.query = query
        self.database = database
        self.output_location = output_location
        self.client = boto3.client(
            "athena",
            aws_access_key_id=aws.access_key_id,
            aws_secret_access_key=aws.secret_access_key,
            region_name=aws.region,
        )

    def load(self) -> pd.DataFrame:
        logger.info("Submitting Athena query")
        response = self.client.start_query_execution(
            QueryString=self.query,
            QueryExecutionContext={"Database": self.database},
            ResultConfiguration={"OutputLocation": self.output_location},
        )

        exec_id = response["QueryExecutionId"]
        while True:
            status = self.client.get_query_execution(QueryExecutionId=exec_id)
            state = status["QueryExecution"]["Status"]["State"]
            if state in ["SUCCEEDED", "FAILED", "CANCELLED"]:
                break
            time.sleep(2)

        if state != "SUCCEEDED":
            raise Exception(f"Athena query failed with state: {state}")

        s3_output = f"{self.output_location}{exec_id}.csv"
        return pd.read_csv(s3_output)
