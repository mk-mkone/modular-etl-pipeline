import os
import boto3
import json


class SecretsManager:
    def __init__(self, region_name=None):
        self.region = region_name or os.getenv("AWS_REGION", "us-east-1")
        self.client = boto3.client("secretsmanager", region_name=self.region)

    def get_secret(self, secret_name: str) -> dict:
        response = self.client.get_secret_value(SecretId=secret_name)
        secret = response["SecretString"]
        return json.loads(secret)
