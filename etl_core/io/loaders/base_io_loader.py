from abc import ABC, abstractmethod
from typing import Any


class BaseLoader(ABC):
    """
    Abstract base class for all data loaders (sources).
    """

    @abstractmethod
    def load(self) -> Any:
        """Load data and return it."""
        pass
