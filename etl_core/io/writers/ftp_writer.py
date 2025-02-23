import pandas as pd
from ftplib import FTP
import io
from etl_core.io.writers.base_io_writer import BaseWriter
from etl_core.config import logger


class FTPWriter(BaseWriter):
    """
    Writes a CSV to an FTP server from a pandas DataFrame.
    """

    def __init__(self, host: str, username: str, password: str, filepath: str):
        self.host = host
        self.username = username
        self.password = password
        self.filepath = filepath

    def write(self, data: pd.DataFrame) -> None:
        logger.info(f"Uploading CSV to FTP: {self.host}/{self.filepath}")
        buffer = io.StringIO()
        data.to_csv(buffer, index=False)
        buffer.seek(0)

        ftp = FTP(self.host)
        ftp.login(self.username, self.password)
        ftp.storbinary(
            f"STOR {self.filepath}", io.BytesIO(buffer.read().encode("utf-8"))
        )
        ftp.quit()
