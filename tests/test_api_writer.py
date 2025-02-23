import pandas as pd
from unittest.mock import patch
from etl_core.io.writers.api_writer import APIWriter


@patch("etl_core.io.writers.api_writer.requests.post")
def test_api_writer_posts_records(mock_post):
    df = pd.DataFrame([{"id": 1}, {"id": 2}])

    mock_post.return_value.status_code = 200

    writer = APIWriter(url="https://api.test/submit")
    writer.write(df)

    assert mock_post.call_count == 2
    called_payloads = [call.kwargs["json"] for call in mock_post.call_args_list]
    assert {"id": 1} in called_payloads
