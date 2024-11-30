from etl_core.base import SourceTask, TransformTask, TargetTask

# Simulate a full mini-pipeline with multiple task steps

class Step1(SourceTask):
    def load(self):
        return [1, 2, 3]

class Step2(TransformTask):
    def requires(self):
        return [Step1()]

    def transform(self, data):
        return [x + 1 for x in data]

class Step3(TransformTask):
    def requires(self):
        return [Step2()]

    def transform(self, data):
        return [x * 10 for x in data]

class FinalTarget(TargetTask):
    def requires(self):
        return [Step3()]

    def write(self, data):
        print("Final Pipeline Output:", data)
        self.output = data

# ---------------------- Integration Test ----------------------

def test_pipeline_end_to_end(capfd):
    target = FinalTarget()
    target.run()

    out, _ = capfd.readouterr()
    assert "Final Pipeline Output:" in out
    assert "[20, 30, 40]" in out
