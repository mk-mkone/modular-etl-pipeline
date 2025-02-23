import pandas as pd
from etl_core.io.loaders.base_io_loader import BaseLoader
from etl_core.config import logger


class CSVLoader(BaseLoader):
    """
    Loads data from a CSV file into a pandas DataFrame.
    """

    def __init__(self, filepath: str, sep: str = ",", encoding: str = "utf-8"):
        self.filepath = filepath
        self.sep = sep
        self.encoding = encoding

    def load(self) -> pd.DataFrame:
        logger.info(f"Loading CSV file from {self.filepath}")
        return pd.read_csv(self.filepath, sep=self.sep, encoding=self.encoding)
