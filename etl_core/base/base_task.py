from abc import ABC, abstractmethod
from typing import Any, List


class BaseTask(ABC):
    """
    Abstract base class for all ETL tasks.
    Defines a standard interface for dependency resolution and execution.
    """

    @abstractmethod
    def execute(self) -> Any:
        """Execute the task and return its output."""
        pass

    def requires(self) -> List["BaseTask"]:
        """Optional: list of dependent tasks to be executed before this one."""
        return []

    def __call__(self):
        return self.execute()
