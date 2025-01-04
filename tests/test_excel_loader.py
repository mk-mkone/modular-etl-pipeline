import pandas as pd
import pytest
from etl_core.io.loaders.excel_loader import ExcelLoader

def test_excel_loader_reads_sheet(tmp_path):
    # Create temp Excel file
    file = tmp_path / "test.xlsx"
    df = pd.DataFrame({ "a": [10, 20], "b": ["x", "y"] })
    df.to_excel(file, index=False)

    # Load with ExcelLoader
    loader = ExcelLoader(str(file))
    result = loader.load()

    pd.testing.assert_frame_equal(result, df)