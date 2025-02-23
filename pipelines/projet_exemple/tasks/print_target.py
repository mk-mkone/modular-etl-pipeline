from etl_core.base import TargetTask
from pipelines.projet_exemple.tasks.enriched_orders_transform import (
    EnrichedOrdersTransform,
)
from etl_core.config import logger


class PrintTarget(TargetTask):
    def requires(self):
        return [EnrichedOrdersTransform()]

    def write(self, data):
        logger.info("Final Result:")
        print(data)
        self.output = data

    def execute(self):
        input_data = [dep.execute() for dep in self.requires()]
        self.write(input_data[0])
