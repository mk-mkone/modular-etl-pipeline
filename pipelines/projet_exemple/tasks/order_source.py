from etl_core.base import SourceTask
import pandas as pd


class OrdersSource(SourceTask):
    def load(self):
        return pd.DataFrame(
            {
                "order_id": [101, 102, 103],
                "user_id": [1, 2, 2],
                "amount": [250, 100, 80],
            }
        )

    def execute(self):
        self.data = self.load()
        return self.data
