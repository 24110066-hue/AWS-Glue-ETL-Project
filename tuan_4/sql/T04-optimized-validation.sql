-- WEEK 4 - T04 OPTIMIZATION VALIDATION
-- Student: Tran Nguyen Tan Tien
-- Student ID: 24110061
-- Database: retail_etl_db
-- Region: us-east-1

-- QUERY 01: Full data equivalence
WITH baseline AS (
    SELECT order_id, order_date, product, category,
           quantity, unit_price, city, total_amount,
           year, month
    FROM retail_etl_db.curated_sales
),
optimized AS (
    SELECT order_id, order_date, product, category,
           quantity, unit_price, city, total_amount,
           year, month
    FROM retail_etl_db.curated_sales_optimized
),
baseline_diff AS (
    SELECT * FROM baseline
    EXCEPT ALL
    SELECT * FROM optimized
),
optimized_diff AS (
    SELECT * FROM optimized
    EXCEPT ALL
    SELECT * FROM baseline
)
SELECT
    'Baseline minus Optimized' AS comparison,
    COUNT(*) AS different_records
FROM baseline_diff
UNION ALL
SELECT
    'Optimized minus Baseline',
    COUNT(*)
FROM optimized_diff;

-- QUERY 02: Monthly data equivalence
WITH baseline AS (
    SELECT
        year,
        month,
        COUNT(*) AS records,
        SUM(total_amount) AS revenue
    FROM retail_etl_db.curated_sales
    GROUP BY year, month
),
optimized AS (
    SELECT
        year,
        month,
        COUNT(*) AS records,
        SUM(total_amount) AS revenue
    FROM retail_etl_db.curated_sales_optimized
    GROUP BY year, month
)
SELECT
    COALESCE(b.year, o.year) AS year,
    COALESCE(b.month, o.month) AS month,
    b.records AS baseline_records,
    o.records AS optimized_records,
    b.revenue AS baseline_revenue,
    o.revenue AS optimized_revenue,
    CASE
        WHEN b.records = o.records
         AND b.revenue = o.revenue
        THEN 'PASS'
        ELSE 'FAIL'
    END AS result
FROM baseline b
FULL OUTER JOIN optimized o
    ON b.year = o.year
   AND b.month = o.month
ORDER BY
    CAST(COALESCE(b.year, o.year) AS INTEGER),
    CAST(COALESCE(b.month, o.month) AS INTEGER);