import pandas as pd
import requests
from etl_core.io.writers.base_io_writer import BaseWriter
from etl_core.config import logger


class APIWriter(BaseWriter):
    """
    Sends DataFrame rows to a REST API via POST.
    """

    def __init__(self, url: str, headers: dict = None):
        self.url = url
        self.headers = headers or {}

    def write(self, data: pd.DataFrame) -> None:
        logger.info(f"Sending data to API: {self.url}")
        for record in data.to_dict(orient="records"):
            response = requests.post(self.url, json=record, headers=self.headers)
            response.raise_for_status()
