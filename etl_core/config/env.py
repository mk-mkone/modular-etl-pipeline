import os


class EnvironmentConfig:
    """Configuration related to the runtime environment (dev/staging/prod)."""

    def __init__(self):
        self.environment = os.getenv("ENVIRONMENT", "development")
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
