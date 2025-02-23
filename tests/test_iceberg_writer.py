import pandas as pd
from unittest.mock import patch, MagicMock
from etl_core.io.writers.iceberg_writer import IcebergWriter


@patch("etl_core.io.writers.iceberg_writer.load_catalog")
def test_iceberg_writer_appends_data(mock_load_catalog):
    df = pd.DataFrame({"id": [1]})

    mock_table = MagicMock()
    mock_catalog = MagicMock()
    mock_catalog.load_table.return_value = mock_table
    mock_load_catalog.return_value = mock_catalog

    writer = IcebergWriter(catalog_name="test_catalog", table_name="my_table")
    writer.write(df)

    mock_table.append.assert_called_once_with(df)
