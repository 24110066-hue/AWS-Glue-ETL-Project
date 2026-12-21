
import sys
import unittest
from pathlib import Path
from datetime import date
from decimal import Decimal

from pyspark.sql import SparkSession

WEEK3 = Path(__file__).resolve().parents[1]

sys.path.insert(
    0, str(WEEK3 / "scripts")
)

from glue_etl_optimized import clean_sales, COLUMNS


def make_row(
    order_id,
    order_date="2026-03-15",
    product="Keyboard",
    category="Accessories",
    quantity="3",
    unit_price="350000",
    city="Ha Noi"
):
    return (
        order_id,
        order_date,
        product,
        category,
        quantity,
        unit_price,
        city
    )


class TestOptimizedGlueETL(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.spark = (
            SparkSession.builder
            .master("local[2]")
            .appName("Tien-Week3-Optimized-ETL-Tests")
            .config("spark.ui.enabled", "false")
            .config("spark.sql.shuffle.partitions", "2")
            .getOrCreate()
        )

        cls.spark.sparkContext.setLogLevel("ERROR")

        duplicate = make_row("A")

        rows = [
            duplicate,
            duplicate,
            make_row("B", product=""),
            make_row("C", quantity="-1"),
            make_row("D", unit_price=""),
            make_row("E", city="  Da Nang  "),
            make_row("F")
        ]

        raw = cls.spark.createDataFrame(
            rows, COLUMNS
        )

        cls.result, cls.metrics = clean_sales(raw)

        cls.actual = {
            row.order_id: row
            for row in cls.result.collect()
        }

    @classmethod
    def tearDownClass(cls):
        cls.result.unpersist()
        cls.spark.stop()

    def test_01_missing_product(self):
        self.assertNotIn("B", self.actual)

    def test_02_negative_quantity(self):
        self.assertNotIn("C", self.actual)

    def test_03_missing_price(self):
        self.assertNotIn("D", self.actual)

    def test_04_trim_city(self):
        self.assertEqual(
            self.actual["E"].city, "Da Nang"
        )
        self.assertEqual(
            self.metrics["trimmed_fields"], 1
        )

    def test_05_duplicates(self):
        self.assertEqual(
            self.metrics["duplicates_removed"], 1
        )
        self.assertEqual(
            self.metrics["output_rows"], 3
        )

    def test_06_keep_valid_rows(self):
        self.assertEqual(
            set(self.actual), {"A", "E", "F"}
        )

    def test_07_total_amount(self):
        self.assertEqual(
            self.actual["F"].total_amount,
            Decimal("1050000")
        )

    def test_08_partition_columns(self):
        row = self.actual["F"]

        self.assertEqual(
            row.order_date, date(2026, 3, 15)
        )
        self.assertEqual(row.year, 2026)
        self.assertEqual(row.month, 3)

    def test_09_data_types(self):
        types = dict(self.result.dtypes)

        self.assertEqual(
            types["order_date"], "date"
        )
        self.assertEqual(
            types["quantity"], "int"
        )
        self.assertEqual(
            types["unit_price"], "decimal(18,0)"
        )
        self.assertEqual(
            types["total_amount"], "decimal(28,0)"
        )

    def test_10_quality_metrics(self):
        self.assertEqual(
            self.metrics["input_rows"], 7
        )
        self.assertEqual(
            self.metrics["invalid_rows_removed"], 3
        )
        self.assertEqual(
            self.metrics["removed_rows"], 4
        )
        self.assertEqual(
            self.metrics["retention_pct"], 42.86
        )

    def test_11_invalid_types_and_conflicts(self):
        rows = [
            make_row("X", order_date="2026-02-30"),
            make_row("Y", quantity="abc"),
            make_row("Z", unit_price="0"),
            make_row("K", quantity="1"),
            make_row("K", quantity="2"),
            make_row("GOOD")
        ]

        raw = self.spark.createDataFrame(
            rows, COLUMNS
        )

        result, metrics = clean_sales(raw)

        try:
            actual_ids = {
                row.order_id
                for row in result.collect()
            }

            self.assertEqual(
                actual_ids, {"GOOD"}
            )
            self.assertEqual(
                metrics["conflict_rows_removed"], 2
            )
            self.assertEqual(
                metrics["removed_rows"], 5
            )

        finally:
            result.unpersist()


if __name__ == "__main__":
    unittest.main(verbosity=2)

