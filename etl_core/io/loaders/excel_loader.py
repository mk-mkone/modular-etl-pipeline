import pandas as pd
from etl_core.io.loaders.base_io_loader import BaseLoader
from etl_core.config import logger


class ExcelLoader(BaseLoader):
    """
    Loads data from an Excel file into a pandas DataFrame.
    """

    def __init__(self, filepath: str, sheet_name: str = 0):
        self.filepath = filepath
        self.sheet_name = sheet_name

    def load(self) -> pd.DataFrame:
        logger.info(
            f"Loading Excel file from {self.filepath}, sheet: {self.sheet_name}"
        )
        return pd.read_excel(self.filepath, sheet_name=self.sheet_name)
