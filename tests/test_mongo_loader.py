import pandas as pd
import pytest
import mongomock
from etl_core.io.loaders.mongo_loader import MongoLoader


def test_mongo_loader_reads_documents(monkeypatch):
    mock_client = mongomock.MongoClient()
    db = mock_client["testdb"]
    coll = db["people"]
    data = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
    coll.insert_many(data)

    monkeypatch.setattr(
        "etl_core.io.loaders.mongo_loader.MongoClient", lambda uri: mock_client
    )

    loader = MongoLoader(uri="mongodb://fake", database="testdb", collection="people")
    df = loader.load()

    expected = pd.DataFrame(data)
    df = df[expected.columns]
    pd.testing.assert_frame_equal(df.reset_index(drop=True), expected)
