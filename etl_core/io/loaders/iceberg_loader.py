import pandas as pd
from pyiceberg.catalog import load_catalog
from etl_core.io.loaders.base_io_loader import BaseLoader
from etl_core.config import logger


class IcebergLoader(BaseLoader):
    """
    Loads data from an Apache Iceberg table into a pandas DataFrame.
    Requires a properly configured Iceberg catalog.
    """

    def __init__(self, catalog_name: str, table_name: str):
        self.catalog_name = catalog_name
        self.table_name = table_name

    def load(self) -> pd.DataFrame:
        logger.info(f"Loading Iceberg table {self.catalog_name}.{self.table_name}")
        catalog = load_catalog(self.catalog_name)
        table = catalog.load_table(self.table_name)
        return table.to_pandas()
