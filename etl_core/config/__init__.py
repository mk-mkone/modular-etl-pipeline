from pathlib import Path
from dotenv import load_dotenv

# Load .env from project root
ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
if ENV_PATH.exists():
    load_dotenv(dotenv_path=ENV_PATH)

from .aws import AWSConfig
from .env import EnvironmentConfig
from .logging import setup_logger
from .secrets import SecretsManager

aws = AWSConfig()
env = EnvironmentConfig()
logger = setup_logger("etl")
secrets = SecretsManager(region_name=aws.region)
