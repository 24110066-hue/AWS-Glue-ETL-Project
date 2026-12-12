SHOW TABLES IN retail_etl_db;



SELECT COUNT(*) AS raw_rows
FROM retail_etl_db.raw_sales;



SELECT COUNT(*) AS curated_rows
FROM retail_etl_db.curated_sales;



WITH raw AS (
    SELECT COUNT(*) AS n
    FROM retail_etl_db.raw_sales
),
curated AS (
    SELECT COUNT(*) AS n
    FROM retail_etl_db.curated_sales
)
SELECT
    raw.n AS input_rows,
    curated.n AS output_rows,
    raw.n - curated.n AS removed_rows,
    ROUND(
        100.0 * CAST(curated.n AS DOUBLE)
        / NULLIF(raw.n, 0), 2
    ) AS retention_pct
FROM raw
CROSS JOIN curated;



SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT order_id) AS unique_orders,
    COUNT(*) - COUNT(DISTINCT order_id)
        AS duplicates
FROM retail_etl_db.curated_sales;




SELECT
    order_id,
    COUNT(*) AS occurrences
FROM retail_etl_db.curated_sales
GROUP BY order_id
HAVING COUNT(*) > 1;



SELECT
    COUNT_IF(
        product IS NULL
        OR TRIM(product) = ''
    ) AS missing_product,

    COUNT_IF(
        quantity IS NULL
        OR quantity <= 0
    ) AS invalid_quantity,

    COUNT_IF(
        unit_price IS NULL
        OR unit_price <= 0
    ) AS invalid_price,

    COUNT_IF(
        city IS NULL
        OR TRIM(city) = ''
        OR city <> TRIM(city)
    ) AS invalid_city,

    COUNT_IF(
        total_amount IS NULL
        OR total_amount <> quantity * unit_price
    ) AS invalid_total_amount,

    COUNT_IF(
        order_id IS NULL
        OR TRIM(order_id) = ''
        OR order_date IS NULL
        OR category IS NULL
        OR TRIM(category) = ''
    ) AS other_invalid_fields

FROM retail_etl_db.curated_sales;




SHOW PARTITIONS retail_etl_db.curated_sales;



SELECT
    year,
    month,
    COUNT(*) AS total_rows
FROM retail_etl_db.curated_sales
GROUP BY year, month
ORDER BY
    CAST(year AS INTEGER),
    CAST(month AS INTEGER);



SELECT
    COUNT(*) AS invalid_partitions
FROM retail_etl_db.curated_sales
WHERE order_date IS NULL
   OR TRY_CAST(year AS INTEGER) IS NULL
   OR TRY_CAST(month AS INTEGER) IS NULL
   OR TRY_CAST(year AS INTEGER) <> YEAR(order_date)
   OR TRY_CAST(month AS INTEGER) <> MONTH(order_date);




SELECT
    category,
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_revenue
FROM retail_etl_db.curated_sales
GROUP BY category
ORDER BY total_revenue DESC;




SELECT
    year,
    month,
    COUNT(*) AS total_orders,
    SUM(total_amount) AS revenue
FROM retail_etl_db.curated_sales
GROUP BY year, month
ORDER BY
    CAST(year AS INTEGER),
    CAST(month AS INTEGER);


