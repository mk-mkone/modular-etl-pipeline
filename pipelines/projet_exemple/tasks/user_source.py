from etl_core.base import SourceTask
import pandas as pd

class UsersSource(SourceTask):
    def load(self):
        return pd.DataFrame({
            "user_id": [1, 2, 3],
            "name": ["Alice", "Bob", "Charlie"]
        })

    def execute(self):
        self.data = self.load()
        return self.data