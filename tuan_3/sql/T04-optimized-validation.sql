-- ============================================================
-- WEEK 3 - T04: OPTIMIZED PARQUET VALIDATION
-- Sinh vien: Tran Nguyen Tan Tien
-- MSSV: 24110061
-- Region: us-east-1
-- Database: retail_etl_db
-- Engine: Athena v3
-- ============================================================


SHOW CREATE TABLE retail_etl_db.curated_sales;


CREATE EXTERNAL TABLE IF NOT EXISTS retail_etl_db.curated_sales_optimized (
    order_id STRING,
    order_date DATE,
    product STRING,
    category STRING,
    quantity INT,
    unit_price DECIMAL(18,0),
    city STRING,
    total_amount DECIMAL(28,0)
)
PARTITIONED BY (
    year STRING,
    month STRING
)
STORED AS PARQUET
LOCATION 's3://aws-glue-etl-24110066-24110061/experimental/curated/sales/'
TBLPROPERTIES (
    'classification' = 'parquet'
);



MSCK REPAIR TABLE retail_etl_db.curated_sales_optimized;


SHOW PARTITIONS retail_etl_db.curated_sales_optimized;


SELECT
    'Original Parquet' AS dataset,
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS unique_orders
FROM retail_etl_db.curated_sales

UNION ALL

SELECT
    'Optimized Parquet' AS dataset,
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS unique_orders
FROM retail_etl_db.curated_sales_optimized;


SELECT
    'Original Parquet' AS dataset,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_revenue
FROM retail_etl_db.curated_sales

UNION ALL

SELECT
    'Optimized Parquet' AS dataset,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_revenue
FROM retail_etl_db.curated_sales_optimized;


WITH original AS (
    SELECT
        year,
        month,
        COUNT(*) AS total_orders,
        SUM(total_amount) AS revenue
    FROM retail_etl_db.curated_sales
    GROUP BY year, month
),
optimized AS (
    SELECT
        year,
        month,
        COUNT(*) AS total_orders,
        SUM(total_amount) AS revenue
    FROM retail_etl_db.curated_sales_optimized
    GROUP BY year, month
)
SELECT
    COALESCE(o.year, p.year) AS year,
    COALESCE(o.month, p.month) AS month,
    o.total_orders AS original_orders,
    p.total_orders AS optimized_orders,
    o.revenue AS original_revenue,
    p.revenue AS optimized_revenue,
    CASE
        WHEN o.total_orders = p.total_orders
         AND o.revenue = p.revenue
        THEN 'PASS'
        ELSE 'FAIL'
    END AS status
FROM original o
FULL OUTER JOIN optimized p
    ON o.year = p.year
    AND o.month = p.month
ORDER BY
    COALESCE(o.year, p.year),
    CAST(COALESCE(o.month, p.month) AS INTEGER);


WITH original_only AS (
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

    EXCEPT ALL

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
optimized_only AS (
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

    EXCEPT ALL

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
)
SELECT
    'Original only' AS comparison,
    COUNT(*) AS different_rows
FROM original_only

UNION ALL

SELECT
    'Optimized only' AS comparison,
    COUNT(*) AS different_rows
FROM optimized_only;


