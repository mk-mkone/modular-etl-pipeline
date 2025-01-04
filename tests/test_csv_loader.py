import pandas as pd
import pytest
from etl_core.io.loaders.csv_loader import CSVLoader

def test_csv_loader_reads_file(tmp_path):
    # Create temp CSV
    file = tmp_path / "test.csv"
    df = pd.DataFrame({ "x": [1, 2], "y": ["a", "b"] })
    df.to_csv(file, index=False)

    # Load with CSVLoader
    loader = CSVLoader(str(file))
    result = loader.load()

    pd.testing.assert_frame_equal(result, df)