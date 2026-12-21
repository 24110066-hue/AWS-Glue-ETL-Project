import sys
import json
import unittest
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

ROOT = Path(__file__).resolve().parents[2]

sys.path.insert(0, str(ROOT / "tuan_2" / "scripts"))
sys.path.insert(0, str(ROOT / "tuan_3" / "scripts"))

from glue_etl import clean_sales as clean_original
from glue_etl_optimized import clean_sales as clean_optimized


class TestETLEquivalence(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.spark = (
            SparkSession.builder
            .master("local[2]")
            .appName("Tien-Week3-ETL-Equivalence")
            .config("spark.ui.enabled", "false")
            .config("spark.sql.shuffle.partitions", "4")
            .getOrCreate()
        )

        cls.spark.sparkContext.setLogLevel("ERROR")

        csv_path = ROOT / "tuan_1" / "data" / "sales.csv"

        cls.raw = (
            cls.spark.read
            .option("header", "true")
            .option("inferSchema", "false")
            .option("ignoreLeadingWhiteSpace", "false")
            .option("ignoreTrailingWhiteSpace", "false")
            .option("mode", "FAILFAST")
            .csv(csv_path.as_posix())
        )

        cls.original, cls.original_metrics = clean_original(
            cls.raw
        )

        cls.optimized, cls.optimized_metrics = clean_optimized(
            cls.raw
        )

    @classmethod
    def tearDownClass(cls):
        print("\nORIGINAL_METRICS")
        print(json.dumps(cls.original_metrics, indent=4))

        print("\nOPTIMIZED_METRICS")
        print(json.dumps(cls.optimized_metrics, indent=4))

        cls.original.unpersist()
        cls.optimized.unpersist()
        cls.spark.stop()

    def test_01_input_rows(self):
        self.assertEqual(self.raw.count(), 10100)

    def test_02_output_rows(self):
        self.assertEqual(self.original.count(), 9867)
        self.assertEqual(self.optimized.count(), 9867)

    def test_03_quality_metrics(self):
        self.assertEqual(
            self.original_metrics,
            self.optimized_metrics
        )

    def test_04_duplicates_removed(self):
        self.assertEqual(
            self.optimized_metrics["duplicates_removed"],
            100
        )

    def test_05_invalid_rows_removed(self):
        self.assertEqual(
            self.optimized_metrics["invalid_rows_removed"],
            133
        )

    def test_06_trimmed_fields(self):
        self.assertEqual(
            self.optimized_metrics["trimmed_fields"],
            40
        )

    def test_07_unique_orders(self):
        unique_orders = (
            self.optimized
            .select("order_id")
            .distinct()
            .count()
        )

        self.assertEqual(unique_orders, 9867)

    def test_08_total_amount(self):
        invalid = self.optimized.where(
            F.col("total_amount").isNull()
            | (
                F.col("total_amount")
                != F.col("quantity") * F.col("unit_price")
            )
        ).count()

        self.assertEqual(invalid, 0)

    def test_09_partitions(self):
        invalid = self.optimized.where(
            F.col("year").isNull()
            | F.col("month").isNull()
            | (F.col("year") != F.year("order_date"))
            | (F.col("month") != F.month("order_date"))
        ).count()

        self.assertEqual(invalid, 0)

        partitions = (
            self.optimized
            .select("year", "month")
            .distinct()
            .count()
        )

        self.assertEqual(partitions, 12)

    def test_10_schema_equivalence(self):
        self.assertEqual(
            self.original.schema,
            self.optimized.schema
        )

    def test_11_full_data_equivalence(self):
        original_only = self.original.exceptAll(
            self.optimized
        ).count()

        optimized_only = self.optimized.exceptAll(
            self.original
        ).count()

        self.assertEqual(original_only, 0)
        self.assertEqual(optimized_only, 0)

    def test_12_retention_rate(self):
        self.assertEqual(
            self.optimized_metrics["retention_pct"],
            97.69
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)