from etl_core.base import SourceTask, TransformTask, TargetTask

# Simulate a full mini-pipeline with multiple task steps


class Step1(SourceTask):
    def load(self):
        return [1, 2, 3]

    def execute(self):
        self.data = self.load()
        return self.data


class Step2(TransformTask):
    def requires(self):
        return [Step1()]

    def transform(self, data):
        return [x + 1 for x in data]

    def execute(self):
        inputs = [dep.execute() for dep in self.requires()]
        self.data = self.transform(inputs[0])
        return self.data


class Step3(TransformTask):
    def requires(self):
        return [Step2()]

    def transform(self, data):
        return [x * 10 for x in data]

    def execute(self):
        inputs = [dep.execute() for dep in self.requires()]
        self.data = self.transform(inputs[0])
        return self.data


class FinalTarget(TargetTask):
    def requires(self):
        return [Step3()]

    def write(self, data):
        print("Final Pipeline Output:", data)
        self.output = data

    def execute(self):
        inputs = [dep.execute() for dep in self.requires()]
        self.write(inputs[0])


# ---------------------- Integration Test ----------------------


def test_pipeline_end_to_end(capfd):
    target = FinalTarget()
    target.execute()

    out, _ = capfd.readouterr()
    assert "Final Pipeline Output:" in out
    assert "[20, 30, 40]" in out
