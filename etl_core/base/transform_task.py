from abc import abstractmethod
from typing import Any
from .base_task import BaseTask


class TransformTask(BaseTask):
    @abstractmethod
    def transform(self, *inputs: Any) -> Any:
        """Transform input data and return the result."""
        pass

    def run(self) -> Any:
        inputs = [task.run() for task in self.requires()]
        return self.transform(*inputs)
