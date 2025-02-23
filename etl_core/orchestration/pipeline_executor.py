from typing import List, Callable, Optional, Dict, Set
from etl_core.base.base_task import BaseTask
from etl_core.config import logger


class PipelineExecutor:
    """
    Executes a DAG of ETL tasks with dependency management.
    Each task must implement BaseTask and declare its dependencies.
    Supports optional hooks: on_start, on_success, on_failure.
    """

    def __init__(
        self,
        tasks: List[BaseTask],
        dependencies: Optional[Dict[str, List[str]]] = None,
        on_start: Optional[Callable[[BaseTask], None]] = None,
        on_success: Optional[Callable[[BaseTask], None]] = None,
        on_failure: Optional[Callable[[BaseTask, Exception], None]] = None,
    ):
        self.task_map = {task.__class__.__name__: task for task in tasks}
        self.dependencies = dependencies or {}
        self.on_start = on_start
        self.on_success = on_success
        self.on_failure = on_failure
        self.execution_order = self._resolve_execution_order()

    def _resolve_execution_order(self) -> List[BaseTask]:
        visited: Set[str] = set()
        temp_mark: Set[str] = set()
        result: List[str] = []

        def visit(node: str):
            if node in temp_mark:
                raise ValueError(f"Cyclic dependency detected at task: {node}")
            if node not in visited:
                temp_mark.add(node)
                for dep in self.dependencies.get(node, []):
                    visit(dep)
                temp_mark.remove(node)
                visited.add(node)
                result.append(node)

        for task_name in self.task_map:
            visit(task_name)

        return [self.task_map[name] for name in result]

    def run(self):
        logger.info("Starting DAG pipeline execution")
        for task in self.execution_order:
            logger.info(f"Executing task: {task.__class__.__name__}")
            if self.on_start:
                self.on_start(task)
            try:
                task.execute()
                if self.on_success:
                    self.on_success(task)
            except Exception as e:
                logger.error(f"Task failed: {task.__class__.__name__} with error: {e}")
                if self.on_failure:
                    self.on_failure(task, e)
                raise
        logger.info("DAG pipeline execution completed")
