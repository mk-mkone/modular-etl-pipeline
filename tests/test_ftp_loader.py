import pandas as pd
import pytest
from unittest.mock import patch, MagicMock
from etl_core.io.loaders.ftp_loader import FTPLoader
import io


@patch("etl_core.io.loaders.ftp_loader.FTP")
def test_ftp_loader_reads_csv(mock_ftp_class):
    # Mock FTP response
    df = pd.DataFrame({"a": [1, 2], "b": ["x", "y"]})
    buffer = io.BytesIO()
    df.to_csv(buffer, index=False)
    buffer.seek(0)

    # Setup mock FTP object
    mock_ftp = MagicMock()
    mock_ftp.retrbinary.side_effect = lambda cmd, callback: callback(buffer.getvalue())
    mock_ftp_class.return_value = mock_ftp

    loader = FTPLoader(
        host="ftp.fake", username="user", password="pass", filepath="test.csv"
    )
    result = loader.load()

    pd.testing.assert_frame_equal(result, df)
