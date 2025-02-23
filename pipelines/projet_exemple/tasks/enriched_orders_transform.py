import yaml
from pathlib import Path
import pandas as pd
from etl_core.base import TransformTask
from pipelines.projet_exemple.tasks.user_source import UsersSource
from pipelines.projet_exemple.tasks.order_source import OrdersSource


class EnrichedOrdersTransform(TransformTask):
    def requires(self):
        return [UsersSource(), OrdersSource()]

    def transform(self, data):
        config_path = Path(__file__).parent.parent / "config/settings.yaml"
        with open(config_path) as f:
            config = yaml.safe_load(f)

        users, orders = data
        joined = pd.merge(orders, users, on=config["join_on"])
        return joined[joined[config["filter"]["field"]] > config["filter"]["min"]]

    def execute(self):
        inputs = [dep.execute() for dep in self.requires()]
        self.data = self.transform(inputs)
        return self.data
