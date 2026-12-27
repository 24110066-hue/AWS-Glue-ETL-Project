
-- ============================================================
-- PROJECT: ETL Pipeline with AWS Glue (PySpark)
-- WEEK 4 - V04: Overall Data Validation
-- Student: Nguyen Huu Vinh
-- Student ID: 24110066
-- Date: 2026-12-27
-- Region: us-east-1
-- Database: retail_etl_db
-- Engine: Amazon Athena v3
-- ============================================================


SELECT 'Raw CSV' AS dataset, COUNT(*) AS total_rows
FROM retail_etl_db.raw_sales

UNION ALL

SELECT 'Baseline Parquet', COUNT(*)
FROM retail_etl_db.curated_sales

UNION ALL

SELECT 'Optimized Parquet', COUNT(*)
FROM retail_etl_db.curated_sales_optimized;


SELECT
    'Baseline Parquet' AS dataset,
    COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_rows
FROM retail_etl_db.curated_sales

UNION ALL

SELECT
    'Optimized Parquet',
    COUNT(*) - COUNT(DISTINCT order_id)
FROM retail_etl_db.curated_sales_optimized;



SELECT
    'Baseline Parquet' AS dataset,
    COUNT(*) AS invalid_rows
FROM retail_etl_db.curated_sales
WHERE order_id IS NULL
   OR order_date IS NULL
   OR product IS NULL
   OR TRIM(product) = ''
   OR quantity IS NULL
   OR quantity <= 0
   OR unit_price IS NULL
   OR unit_price <= 0
   OR total_amount IS NULL
   OR total_amount <> quantity * unit_price

UNION ALL

SELECT
    'Optimized Parquet',
    COUNT(*)
FROM retail_etl_db.curated_sales_optimized
WHERE order_id IS NULL
   OR order_date IS NULL
   OR product IS NULL
   OR TRIM(product) = ''
   OR quantity IS NULL
   OR quantity <= 0
   OR unit_price IS NULL
   OR unit_price <= 0
   OR total_amount IS NULL
   OR total_amount <> quantity * unit_price;



SELECT
    year,
    month,
    COUNT(*) AS total_rows,
    SUM(total_amount) AS total_revenue
FROM retail_etl_db.curated_sales
GROUP BY year, month
ORDER BY year, CAST(month AS INTEGER);



WITH raw_data AS (
    SELECT COUNT(*) AS raw_rows
    FROM retail_etl_db.raw_sales
),
curated_data AS (
    SELECT COUNT(*) AS curated_rows
    FROM retail_etl_db.curated_sales
)
SELECT
    raw_rows,
    curated_rows,
    raw_rows - curated_rows AS removed_rows,
    ROUND(
        100.0 * curated_rows / raw_rows, 2
    ) AS retention_percent
FROM raw_data
CROSS JOIN curated_data;

