from abc import ABC, abstractmethod
from typing import Any


class BaseWriter(ABC):
    """
    Abstract base class for all data writers (targets).
    """

    @abstractmethod
    def write(self, data: Any) -> None:
        """Write the given data to the destination."""
        pass
