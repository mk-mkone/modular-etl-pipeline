from etl_core.orchestration.task_scheduler import TaskScheduler
from etl_core.base import BaseTask


class DummyTask(BaseTask):
    def __init__(self):
        self.executed = False

    def execute(self):
        self.executed = True


def test_scheduler_runs_once(monkeypatch):
    task = DummyTask()

    scheduler = TaskScheduler(tasks=[task], dependencies={}, interval_seconds=5)

    # Monkeypatch la boucle infinie pour une seule itération
    monkeypatch.setattr(
        "etl_core.orchestration.task_scheduler.time.sleep", lambda x: None
    )
    monkeypatch.setattr(
        "etl_core.orchestration.task_scheduler.TaskScheduler.start",
        lambda self: self.executor.run(),
    )

    scheduler.start()
    assert task.executed is True
