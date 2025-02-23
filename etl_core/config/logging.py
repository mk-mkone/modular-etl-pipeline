import logging
from etl_core.config.env import EnvironmentConfig


def setup_logger(name: str) -> logging.Logger:
    env = EnvironmentConfig()
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, env.log_level.upper(), logging.INFO))

    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "[%(asctime)s] %(levelname)s - %(name)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
