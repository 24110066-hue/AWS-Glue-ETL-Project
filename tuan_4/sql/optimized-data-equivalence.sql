
-- ============================================================
-- PROJECT: ETL Pipeline with AWS Glue (PySpark)
-- WEEK 4 - V04: Optimized Data Equivalence
-- Student: Nguyen Huu Vinh
-- Student ID: 24110066
-- Date: 2026-12-27
-- Region: us-east-1
-- Database: retail_etl_db
-- Engine: Amazon Athena v3
-- ============================================================


SELECT
    'Baseline Parquet' AS dataset,
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS unique_orders,
    SUM(total_amount) AS total_revenue
FROM retail_etl_db.curated_sales

UNION ALL

SELECT
    'Optimized Parquet',
    COUNT(*),
    COUNT(DISTINCT order_id),
    SUM(total_amount)
FROM retail_etl_db.curated_sales_optimized;


WITH baseline AS (
    SELECT
        order_id,
        order_date,
        product,
        category,
        quantity,
        unit_price,
        city,
        total_amount,
        year,
        month
    FROM retail_etl_db.curated_sales
),
optimized AS (
    SELECT
        order_id,
        order_date,
        product,
        category,
        quantity,
        unit_price,
        city,
        total_amount,
        year,
        month
    FROM retail_etl_db.curated_sales_optimized
),
baseline_only AS (
    SELECT * FROM baseline
    EXCEPT ALL
    SELECT * FROM optimized
),
optimized_only AS (
    SELECT * FROM optimized
    EXCEPT ALL
    SELECT * FROM baseline
)
SELECT
    'Baseline minus Optimized' AS comparison,
    COUNT(*) AS different_rows
FROM baseline_only

UNION ALL

SELECT
    'Optimized minus Baseline',
    COUNT(*)
FROM optimized_only;



WITH baseline AS (
    SELECT
        year,
        month,
        COUNT(*) AS total_rows,
        SUM(total_amount) AS revenue
    FROM retail_etl_db.curated_sales
    GROUP BY year, month
),
optimized AS (
    SELECT
        year,
        month,
        COUNT(*) AS total_rows,
        SUM(total_amount) AS revenue
    FROM retail_etl_db.curated_sales_optimized
    GROUP BY year, month
)
SELECT
    COALESCE(b.year, o.year) AS year,
    COALESCE(b.month, o.month) AS month,
    b.total_rows AS baseline_rows,
    o.total_rows AS optimized_rows,
    b.revenue AS baseline_revenue,
    o.revenue AS optimized_revenue,
    CASE
        WHEN b.total_rows = o.total_rows
         AND b.revenue = o.revenue
        THEN 'PASS'
        ELSE 'FAIL'
    END AS validation_status
FROM baseline b
FULL OUTER JOIN optimized o
    ON b.year = o.year
   AND b.month = o.month
ORDER BY 1, CAST(COALESCE(b.month, o.month) AS INTEGER);
