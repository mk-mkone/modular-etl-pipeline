from pymongo import MongoClient
from etl_core.io.writers.base_io_writer import BaseWriter
from etl_core.config import logger
import pandas as pd


class MongoWriter(BaseWriter):
    """
    Inserts pandas DataFrame rows as documents into a MongoDB collection.
    """

    def __init__(self, uri: str, database: str, collection: str):
        self.uri = uri
        self.database = database
        self.collection = collection

    def write(self, data: pd.DataFrame) -> None:
        logger.info(f"Writing to MongoDB collection {self.collection}")
        client = MongoClient(self.uri)
        db = client[self.database]
        db[self.collection].insert_many(data.to_dict(orient="records"))
        client.close()
