import pandas as pd
from unittest.mock import patch, MagicMock
from etl_core.io.writers.ftp_writer import FTPWriter
import io


@patch("etl_core.io.writers.ftp_writer.FTP")
def test_ftp_writer_uploads_csv(mock_ftp_class):
    df = pd.DataFrame({"a": [1], "b": ["x"]})

    mock_ftp = MagicMock()
    mock_ftp_class.return_value = mock_ftp

    writer = FTPWriter(
        host="ftp.test", username="user", password="pass", filepath="out.csv"
    )
    writer.write(df)

    assert mock_ftp.storbinary.called
    args, kwargs = mock_ftp.storbinary.call_args
    assert "STOR out.csv" in args[0]
