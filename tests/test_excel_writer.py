import pandas as pd
from etl_core.io.writers.excel_writer import ExcelWriter


def test_excel_writer_creates_xlsx(tmp_path):
    df = pd.DataFrame({"id": [10], "value": ["x"]})
    path = tmp_path / "output.xlsx"

    writer = ExcelWriter(str(path))
    writer.write(df)

    result = pd.read_excel(path)
    pd.testing.assert_frame_equal(result, df)
