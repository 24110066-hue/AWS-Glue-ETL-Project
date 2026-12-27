
import sys
import json
from functools import reduce
from pyspark.sql import functions as F

COLUMNS = [
    "order_id",
    "order_date",
    "product",
    "category",
    "quantity",
    "unit_price",
    "city"
]


def clean_sales(raw):
    raw = raw.select(*COLUMNS)

    input_rows = raw.count()

    # 1. Count fields requiring whitespace correction
    trim_flags = [
        F.when(
            F.col(c) != F.trim(F.col(c)), 1
        ).otherwise(0)
        for c in COLUMNS
    ]

    trimmed_fields = raw.select(
        F.coalesce(
            F.sum(reduce(lambda a, b: a + b, trim_flags)),
            F.lit(0)
        ).alias("n")
    ).first()["n"]

    # 2. Trim fields and convert empty strings to null
    normalized = raw.select(*[
        F.when(
            F.trim(F.col(c)) == "", None
        ).otherwise(
            F.trim(F.col(c))
        ).alias(c)
        for c in COLUMNS
    ])

    # 3. Remove duplicate records
    dedup = normalized.dropDuplicates().cache()
    dedup_rows = dedup.count()

    duplicates_removed = input_rows - dedup_rows

    # Reject conflicting order IDs
    conflicting_ids = (
        dedup
        .where(F.col("order_id").isNotNull())
        .groupBy("order_id")
        .count()
        .where(F.col("count") > 1)
        .select("order_id")
    )

    conflict_rows_removed = dedup.join(
        conflicting_ids,
        "order_id",
        "inner"
    ).count()

    unique_rows = dedup.join(
        conflicting_ids,
        "order_id",
        "left_anti"
    )

    # 4. Convert source strings to expected data types
    typed = (
        unique_rows
        .withColumn(
            "order_date",
            F.when(
                F.col("order_date").rlike(
                    r"^\d{4}-\d{2}-\d{2}$"
                ),
                F.expr("try_cast(order_date as date)")
            )
        )
        .withColumn(
            "quantity",
            F.when(
                F.col("quantity").rlike(r"^-?\d+$"),
                F.expr("try_cast(quantity as int)")
            )
        )
        .withColumn(
            "unit_price",
            F.when(
                F.col("unit_price").rlike(r"^-?\d+$"),
                F.expr(
                    "try_cast(unit_price as decimal(18,0))"
                )
            )
        )
    )

    # 5. Remove invalid records
    valid_condition = reduce(
        lambda a, b: a & b,
        [F.col(c).isNotNull() for c in COLUMNS]
    )

    valid = typed.where(
        valid_condition
        & (F.col("quantity") > 0)
        & (F.col("unit_price") > 0)
    )

    # 6. Transform data and create partition columns
    result = (
        valid
        .withColumn(
            "total_amount",
            (
                F.col("quantity") * F.col("unit_price")
            ).cast("decimal(28,0)")
        )
        .withColumn(
            "year", F.year("order_date")
        )
        .withColumn(
            "month", F.month("order_date")
        )
        .select(
            *COLUMNS,
            "total_amount",
            "year",
            "month"
        )
        .cache()
    )

    output_rows = result.count()

    invalid_rows_removed = dedup_rows - output_rows

    removed_rows = input_rows - output_rows

    retention_pct = round(
        output_rows * 100.0 / input_rows, 2
    ) if input_rows else 0.0

    metrics = {
        "input_rows": input_rows,
        "duplicates_removed": duplicates_removed,
        "after_dedup_rows": dedup_rows,
        "conflict_rows_removed": conflict_rows_removed,
        "invalid_rows_removed": invalid_rows_removed,
        "trimmed_fields": int(trimmed_fields),
        "output_rows": output_rows,
        "removed_rows": removed_rows,
        "retention_pct": retention_pct
    }

    dedup.unpersist()

    return result, metrics


def run_fixture_tests(spark):
    rows = [
        ("A", "2026-01-15", "Mouse",
         "Accessories", "2", "150000", "HCM"),

        ("A", "2026-01-15", "Mouse",
         "Accessories", "2", "150000", "HCM"),

        ("B", "2026-01-15", "",
         "Accessories", "2", "150000", "HCM"),

        ("C", "2026-01-15", "Mouse",
         "Accessories", "-1", "150000", "HCM"),

        ("D", "2026-01-15", "Mouse",
         "Accessories", "2", "", "HCM"),

        ("E", "2026-01-15", "Mouse",
         "Accessories", "2", "150000", "  HCM  ")
    ]

    raw = spark.createDataFrame(rows, COLUMNS)
    result, metrics = clean_sales(raw)

    assert metrics["input_rows"] == 6
    assert metrics["duplicates_removed"] == 1
    assert metrics["invalid_rows_removed"] == 3
    assert metrics["trimmed_fields"] == 1
    assert metrics["output_rows"] == 2

    actual = {
        row.order_id: row
        for row in result.collect()
    }

    assert set(actual) == {"A", "E"}
    assert actual["E"].city == "HCM"
    assert actual["E"].total_amount == 300000
    assert actual["E"].year == 2026
    assert actual["E"].month == 1

    result.unpersist()

    print("FIXTURE_TEST PASS: all five defect groups",
          flush=True)


def main():
    from awsglue.utils import getResolvedOptions
    from awsglue.context import GlueContext
    from awsglue.job import Job
    from pyspark.context import SparkContext

    args = getResolvedOptions(
        sys.argv,
        ["JOB_NAME", "INPUT_PATH", "OUTPUT_PATH"]
    )

    sc = SparkContext.getOrCreate()
    glue_context = GlueContext(sc)
    spark = glue_context.spark_session

    spark.conf.set("spark.sql.shuffle.partitions", "8")

    job = Job(glue_context)
    job.init(args["JOB_NAME"], args)

    input_path = args["INPUT_PATH"]
    output_path = args["OUTPUT_PATH"]

    if not input_path.endswith("/raw/sales/sales.csv"):
        raise ValueError("Unexpected input path")

    if not output_path.endswith("/curated/sales/"):
        raise ValueError("Unexpected output path")

    if input_path.split("/")[2] != output_path.split("/")[2]:
        raise ValueError("Input/output buckets do not match")

    # Smoke test before processing actual data
    run_fixture_tests(spark)

    # Extract
    print("ETL_START", flush=True)

    raw = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "false")
        .option("ignoreLeadingWhiteSpace", "false")
        .option("ignoreTrailingWhiteSpace", "false")
        .option("mode", "FAILFAST")
        .csv(input_path)
    )

    if raw.columns != COLUMNS:
        raise ValueError("Unexpected CSV schema")

    # Transform
    result, metrics = clean_sales(raw)

    if metrics["input_rows"] == 0:
        raise ValueError("Empty CSV input")

    if metrics["output_rows"] == 0:
        raise ValueError("No valid records after cleaning")

    print(
        "QUALITY_METRICS " +
        json.dumps(metrics, sort_keys=True),
        flush=True
    )

    # Load
    (
        result.coalesce(1).write
        .mode("overwrite")
        .option("compression", "snappy")
        .partitionBy("year", "month")
        .parquet(output_path)
    )

    # Validate persisted Parquet output
    saved = spark.read.parquet(output_path)

    saved_rows = saved.count()

    unique_orders = saved.select(
        "order_id"
    ).distinct().count()

    invalid_amounts = saved.where(
        F.col("total_amount").isNull()
        | (
            F.col("total_amount") !=
            F.col("quantity") * F.col("unit_price")
        )
    ).count()

    invalid_partitions = saved.where(
        F.col("year").isNull()
        | F.col("month").isNull()
        | (F.col("year") != F.year("order_date"))
        | (F.col("month") != F.month("order_date"))
    ).count()

    assert saved_rows == metrics["output_rows"]
    assert unique_orders == saved_rows
    assert invalid_amounts == 0
    assert invalid_partitions == 0

    print(
        "PARQUET_VALIDATION PASS " +
        json.dumps({
            "saved_rows": saved_rows,
            "unique_orders": unique_orders,
            "invalid_amounts": invalid_amounts,
            "invalid_partitions": invalid_partitions
        }),
        flush=True
    )

    result.unpersist()

    job.commit()

    print("ETL_COMPLETE", flush=True)


if __name__ == "__main__":
    main()
