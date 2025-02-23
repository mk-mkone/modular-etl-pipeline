from pyiceberg.catalog import load_catalog
from etl_core.io.writers.base_io_writer import BaseWriter
from etl_core.config import logger


class IcebergWriter(BaseWriter):
    """
    Appends data to an Apache Iceberg table from a pandas DataFrame.
    """

    def __init__(self, catalog_name: str, table_name: str):
        self.catalog_name = catalog_name
        self.table_name = table_name

    def write(self, data):
        logger.info(
            f"Appending data to Iceberg table {self.catalog_name}.{self.table_name}"
        )
        catalog = load_catalog(self.catalog_name)
        table = catalog.load_table(self.table_name)
        table.append(data)
