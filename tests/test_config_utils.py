import logging
from etl_core.config.logging import setup_logger


def test_logger_level_setting(monkeypatch):
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    logger = setup_logger("test_logger")
    assert logger.level == logging.DEBUG
    assert any(isinstance(h, logging.StreamHandler) for h in logger.handlers)


# ---------- SecretsManager test with mocking ----------

import boto3
from moto import mock_aws
import json
from etl_core.config.secrets import SecretsManager


@mock_aws
def test_secretsmanager_get_secret():
    client = boto3.client("secretsmanager", region_name="us-east-1")
    secret_name = "my/test/secret"
    secret_value = json.dumps({"user": "admin", "password": "1234"})
    client.create_secret(Name=secret_name, SecretString=secret_value)

    sm = SecretsManager(region_name="us-east-1")
    result = sm.get_secret(secret_name)
    assert result == {"user": "admin", "password": "1234"}
