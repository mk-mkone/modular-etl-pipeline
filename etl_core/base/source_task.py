from abc import abstractmethod
from typing import Any
from .base_task import BaseTask


class SourceTask(BaseTask):
    @abstractmethod
    def load(self) -> Any:
        """Load data from the source and return it."""
        pass

    def run(self) -> Any:
        return self.load()
