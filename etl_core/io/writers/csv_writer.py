import pandas as pd
from etl_core.io.writers.base_io_writer import BaseWriter
from etl_core.config import logger


class CSVWriter(BaseWriter):
    """
    Writes a pandas DataFrame to a local CSV file.
    """

    def __init__(self, filepath: str, sep: str = ",", encoding: str = "utf-8"):
        self.filepath = filepath
        self.sep = sep
        self.encoding = encoding

    def write(self, data: pd.DataFrame) -> None:
        logger.info(f"Writing CSV to {self.filepath}")
        data.to_csv(self.filepath, sep=self.sep, encoding=self.encoding, index=False)
