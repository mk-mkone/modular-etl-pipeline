import pandas as pd
from pymongo import MongoClient
from etl_core.io.loaders.base_io_loader import BaseLoader
from etl_core.config import logger


class MongoLoader(BaseLoader):
    """
    Loads documents from a MongoDB collection into a DataFrame.
    """

    def __init__(self, uri: str, database: str, collection: str, query: dict = None):
        self.uri = uri
        self.database = database
        self.collection = collection
        self.query = query or {}

    def load(self) -> pd.DataFrame:
        logger.info(f"Loading data from MongoDB collection {self.collection}")
        client = MongoClient(self.uri)
        db = client[self.database]
        cursor = db[self.collection].find(self.query)
        df = pd.DataFrame(list(cursor))
        client.close()
        return df
