import pandas as pd
from unittest.mock import patch, MagicMock
from etl_core.io.loaders.iceberg_loader import IcebergLoader


@patch("etl_core.io.loaders.iceberg_loader.load_catalog")
def test_iceberg_loader_reads_table(mock_load_catalog):
    mock_table = MagicMock()
    df = pd.DataFrame({"id": [1, 2]})
    mock_table.to_pandas.return_value = df
    mock_catalog = MagicMock()
    mock_catalog.load_table.return_value = mock_table
    mock_load_catalog.return_value = mock_catalog

    loader = IcebergLoader(catalog_name="local", table_name="my_table")
    result = loader.load()
    pd.testing.assert_frame_equal(result, df)
