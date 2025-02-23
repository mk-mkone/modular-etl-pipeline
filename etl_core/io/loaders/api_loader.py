import pandas as pd
import requests
from etl_core.io.loaders.base_io_loader import BaseLoader
from etl_core.config import logger


class APILoader(BaseLoader):
    """
    Loads data from a REST API endpoint into a pandas DataFrame.
    """

    def __init__(self, url: str, headers: dict = None, params: dict = None):
        self.url = url
        self.headers = headers or {}
        self.params = params or {}

    def load(self) -> pd.DataFrame:
        logger.info(f"Fetching data from API: {self.url}")
        response = requests.get(self.url, headers=self.headers, params=self.params)
        response.raise_for_status()
        data = response.json()
        return pd.DataFrame(data)
