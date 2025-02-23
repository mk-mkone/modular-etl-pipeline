import os
from pathlib import Path
from etl_core.orchestration.dag_visualizer import visualize_dag
from etl_core.base import SourceTask, TransformTask


class DummyA(SourceTask):
    def load(self):
        return []

    def execute(self):
        return []


class DummyB(TransformTask):
    def requires(self):
        return [DummyA()]

    def transform(self, data):
        return data

    def execute(self):
        return self.transform(self.requires()[0].execute())


def test_visualize_dag(tmp_path):
    tasks = [DummyA(), DummyB()]
    deps = {"DummyB": ["DummyA"]}
    output_path = tmp_path / "dag_test"

    visualize_dag(tasks, deps, output_path=str(output_path))

    assert Path(str(output_path) + ".png").exists()
