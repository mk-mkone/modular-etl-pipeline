import pandas as pd
import pytest
from unittest.mock import patch
from etl_core.io.loaders.api_loader import APILoader


@patch("etl_core.io.loaders.api_loader.requests.get")  # mock l'appel HTTP
def test_api_loader_fetches_json(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = [
        {"id": 1, "value": "x"},
        {"id": 2, "value": "y"},
    ]

    loader = APILoader(url="https://api.fake/test")
    df = loader.load()

    expected = pd.DataFrame({"id": [1, 2], "value": ["x", "y"]})
    pd.testing.assert_frame_equal(df, expected)
