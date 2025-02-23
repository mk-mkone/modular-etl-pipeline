import pandas as pd
from etl_core.io.writers.base_io_writer import BaseWriter
from etl_core.config import logger


class ExcelWriter(BaseWriter):
    """
    Writes a pandas DataFrame to an Excel (.xlsx) file.
    """

    def __init__(self, filepath: str, sheet_name: str = "Sheet1"):
        self.filepath = filepath
        self.sheet_name = sheet_name

    def write(self, data: pd.DataFrame) -> None:
        logger.info(f"Writing Excel to {self.filepath} [sheet: {self.sheet_name}]")
        data.to_excel(self.filepath, index=False, sheet_name=self.sheet_name)
