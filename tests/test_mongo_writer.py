import pandas as pd
import mongomock
import pytest
from etl_core.io.writers.mongo_writer import MongoWriter


def test_mongo_writer_inserts_documents(monkeypatch):
    client = mongomock.MongoClient()
    monkeypatch.setattr(
        "etl_core.io.writers.mongo_writer.MongoClient", lambda uri: client
    )

    df = pd.DataFrame([{"name": "Alice"}, {"name": "Bob"}])

    writer = MongoWriter(uri="mongodb://fake", database="test", collection="people")
    writer.write(df)

    coll = client["test"]["people"]
    docs = list(coll.find())
    assert len(docs) == 2
    assert docs[0]["name"] in ["Alice", "Bob"]
