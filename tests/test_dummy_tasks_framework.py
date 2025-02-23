import pytest
from etl_core.base import SourceTask, TransformTask, TargetTask

# Dummy implementations with execute() defined


class DummySource(SourceTask):
    def load(self):
        return [1, 2, 3, 4, 5]

    def execute(self):
        self.data = self.load()
        return self.data


class DummyTransform(TransformTask):
    def requires(self):
        return [DummySource()]

    def transform(self, data):
        return [x * 2 for x in data]

    def execute(self):
        inputs = [dep.execute() for dep in self.requires()]
        self.data = self.transform(inputs[0])
        return self.data


class DummyTarget(TargetTask):
    def requires(self):
        return [DummyTransform()]

    def write(self, data):
        print("Final Output:", data)

    def execute(self):
        inputs = [dep.execute() for dep in self.requires()]
        self.write(inputs[0])


# ---------------------- Tests ----------------------


@pytest.mark.parametrize(
    "input_data,expected",
    [
        ([1, 2, 3], [2, 4, 6]),
        ([0], [0]),
        ([10, 20], [20, 40]),
    ],
)
def test_transform_parametrized(input_data, expected):
    t = DummyTransform()
    assert t.transform(input_data) == expected


def test_dummy_source_loads_data():
    source = DummySource()
    data = source.execute()
    assert isinstance(data, list)
    assert data == [1, 2, 3, 4, 5]


def test_dummy_transform_doubles_values():
    transform = DummyTransform()
    data = transform.execute()
    assert data == [2, 4, 6, 8, 10]


def test_dummy_target_prints_output(capfd):
    target = DummyTarget()
    target.execute()
    out, _ = capfd.readouterr()
    assert "Final Output: [2, 4, 6, 8, 10]" in out
