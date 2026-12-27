-- WEEK 4 - T03 ATHENA DATA VALIDATION
-- Student: Tran Nguyen Tan Tien
-- Student ID: 24110061
-- Database: retail_etl_db
-- Region: us-east-1

-- QUERY 01: Catalog tables
SHOW TABLES IN retail_etl_db;

-- QUERY 02: Record count validation
SELECT 'Raw' AS dataset, COUNT(*) AS total_records
FROM retail_etl_db.raw_sales
UNION ALL
SELECT 'Baseline', COUNT(*)
FROM retail_etl_db.curated_sales
UNION ALL
SELECT 'Optimized', COUNT(*)
FROM retail_etl_db.curated_sales_optimized;

-- QUERY 03: Duplicate validation
SELECT
    'Baseline' AS dataset,
    COUNT(*) AS total_records,
    COUNT(DISTINCT order_id) AS unique_orders,
    COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_records
FROM retail_etl_db.curated_sales
UNION ALL
SELECT
    'Optimized',
    COUNT(*),
    COUNT(DISTINCT order_id),
    COUNT(*) - COUNT(DISTINCT order_id)
FROM retail_etl_db.curated_sales_optimized;

-- QUERY 04: Invalid data validation
SELECT
    'Baseline' AS dataset,
    COUNT(*) AS invalid_records
FROM retail_etl_db.curated_sales
WHERE order_id IS NULL
   OR TRIM(order_id) = ''
   OR product IS NULL
   OR TRIM(product) = ''
   OR quantity IS NULL
   OR quantity <= 0
   OR unit_price IS NULL
   OR unit_price <= 0
   OR order_date IS NULL
   OR total_amount IS NULL
   OR total_amount <> quantity * unit_price
UNION ALL
SELECT
    'Optimized',
    COUNT(*)
FROM retail_etl_db.curated_sales_optimized
WHERE order_id IS NULL
   OR TRIM(order_id) = ''
   OR product IS NULL
   OR TRIM(product) = ''
   OR quantity IS NULL
   OR quantity <= 0
   OR unit_price IS NULL
   OR unit_price <= 0
   OR order_date IS NULL
   OR total_amount IS NULL
   OR total_amount <> quantity * unit_price;

-- QUERY 05: Total revenue validation
SELECT
    'Baseline' AS dataset,
    COUNT(*) AS total_records,
    SUM(total_amount) AS total_revenue
FROM retail_etl_db.curated_sales
UNION ALL
SELECT
    'Optimized',
    COUNT(*),
    SUM(total_amount)
FROM retail_etl_db.curated_sales_optimized;

-- QUERY 06: Monthly partition validation
SELECT
    year,
    month,
    COUNT(*) AS total_records,
    SUM(total_amount) AS total_revenue
FROM retail_etl_db.curated_sales
GROUP BY year, month
ORDER BY CAST(year AS INTEGER), CAST(month AS INTEGER);

-- QUERY 07: Data retention validation
WITH raw_data AS (
    SELECT COUNT(*) AS raw_records
    FROM retail_etl_db.raw_sales
),
curated_data AS (
    SELECT COUNT(*) AS curated_records
    FROM retail_etl_db.curated_sales
)
SELECT
    raw_records,
    curated_records,
    raw_records - curated_records AS removed_records,
    ROUND(
        100.0 * curated_records / raw_records, 2
    ) AS retention_rate,
    ROUND(
        100.0 * (raw_records - curated_records) / raw_records, 2
    ) AS removal_rate
FROM raw_data
CROSS JOIN curated_data;