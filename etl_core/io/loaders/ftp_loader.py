import pandas as pd
from ftplib import FTP
import io
from etl_core.io.loaders.base_io_loader import BaseLoader
from etl_core.config import logger


class FTPLoader(BaseLoader):
    """
    Loads a CSV file from an FTP server into a pandas DataFrame.
    """

    def __init__(self, host: str, username: str, password: str, filepath: str):
        self.host = host
        self.username = username
        self.password = password
        self.filepath = filepath

    def load(self) -> pd.DataFrame:
        logger.info(f"Downloading file from FTP: {self.host}/{self.filepath}")
        ftp = FTP(self.host)
        ftp.login(self.username, self.password)
        buffer = io.BytesIO()
        ftp.retrbinary(f"RETR {self.filepath}", buffer.write)
        buffer.seek(0)
        ftp.quit()
        return pd.read_csv(buffer)
