import pandas as pd
from etl_core.io.writers.csv_writer import CSVWriter


def test_csv_writer_writes_file(tmp_path):
    df = pd.DataFrame({"x": [1, 2], "y": ["a", "b"]})
    path = tmp_path / "out.csv"

    writer = CSVWriter(str(path))
    writer.write(df)

    result = pd.read_csv(path)
    pd.testing.assert_frame_equal(result, df)
