import pytest
from etl_core.base.base_task import BaseTask
from etl_core.orchestration.pipeline_executor import PipelineExecutor


# Fake task classes
class TaskX(BaseTask):
    def __init__(self):
        self.executed = False

    def execute(self):
        self.executed = True


class TaskY(BaseTask):
    def __init__(self):
        self.executed = False

    def execute(self):
        self.executed = True


class TaskZ(BaseTask):
    def __init__(self):
        self.executed = False

    def execute(self):
        self.executed = True


def test_pipeline_executor_with_dependencies():
    x, y, z = TaskX(), TaskY(), TaskZ()
    tasks = [x, y, z]
    dependencies = {"TaskY": ["TaskX"], "TaskZ": ["TaskX", "TaskY"]}

    executed_order = []

    def on_start(task):
        executed_order.append(task.__class__.__name__)

    executor = PipelineExecutor(
        tasks=tasks, dependencies=dependencies, on_start=on_start
    )
    executor.run()

    assert x.executed
    assert y.executed
    assert z.executed
    assert executed_order == ["TaskX", "TaskY", "TaskZ"]
