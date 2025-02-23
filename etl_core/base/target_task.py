from abc import abstractmethod
from typing import Any
from .base_task import BaseTask


class TargetTask(BaseTask):
    @abstractmethod
    def write(self, data: Any) -> None:
        """Write output data to the target."""
        pass

    def run(self) -> None:
        inputs = [task.run() for task in self.requires()]
        return self.write(*inputs)
