import time
from datetime import datetime
from etl_core.orchestration.pipeline_executor import PipelineExecutor
from etl_core.base.base_task import BaseTask
from typing import List, Dict


class TaskScheduler:
    def __init__(
        self,
        tasks: List[BaseTask],
        dependencies: Dict[str, List[str]],
        interval_seconds: int,
    ):
        self.executor = PipelineExecutor(tasks=tasks, dependencies=dependencies)
        self.interval = interval_seconds

    def start(self):
        print(f"Scheduler started. Pipeline will run every {self.interval} seconds.")
        while True:
            print(f"Running pipeline at {datetime.now().isoformat()}")
            try:
                self.executor.run()
            except Exception as e:
                print(f"Pipeline run failed: {e}")
            time.sleep(self.interval)
