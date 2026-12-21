-- WEEK 3 - T03: Athena Data Validation
-- Sinh vien: Tran Nguyen Tan Tien
-- MSSV: 24110061
-- Database: retail_etl_db
-- Engine: Athena v3

-- Query 01: Kiem tra Data Catalog
SHOW TABLES IN retail_etl_db;


-- Query 02: Doi chieu so luong ban ghi
SELECT 'Raw CSV' AS dataset, COUNT(*) AS total_rows
FROM retail_etl_db.raw_sales

UNION ALL

SELECT 'Curated Parquet' AS dataset, COUNT(*) AS total_rows
FROM retail_etl_db.curated_sales;


-- Query 03: Kiem tra trung lap
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS unique_orders,
    COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_rows
FROM retail_etl_db.curated_sales;


-- Query 04: Kiem tra du lieu khong hop le
SELECT COUNT(*) AS invalid_rows
FROM retail_etl_db.curated_sales
WHERE order_id IS NULL
   OR order_date IS NULL
   OR product IS NULL
   OR TRIM(product) = ''
   OR category IS NULL
   OR city IS NULL
   OR quantity IS NULL
   OR quantity <= 0
   OR unit_price IS NULL
   OR unit_price <= 0;


-- Query 05: Kiem tra tinh chinh xac doanh thu
SELECT COUNT(*) AS invalid_amounts
FROM retail_etl_db.curated_sales
WHERE total_amount IS NULL
   OR total_amount <> quantity * unit_price;


-- Query 06: Kiem tra partition theo nam va thang
SELECT
    year,
    month,
    COUNT(*) AS total_orders,
    SUM(total_amount) AS total_revenue
FROM retail_etl_db.curated_sales
GROUP BY year, month
ORDER BY year, month;


-- Query 07: Kiem tra ty le giu lai du lieu
WITH raw_data AS (
    SELECT COUNT(*) AS total
    FROM retail_etl_db.raw_sales
),
curated_data AS (
    SELECT COUNT(*) AS total
    FROM retail_etl_db.curated_sales
)
SELECT
    r.total AS input_rows,
    c.total AS output_rows,
    r.total - c.total AS removed_rows,
    ROUND(100.0 * c.total / r.total, 2) AS retention_pct
FROM raw_data r
CROSS JOIN curated_data c;