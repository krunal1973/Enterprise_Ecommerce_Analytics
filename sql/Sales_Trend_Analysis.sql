-- 1. Monthly Sales Revenue Trend
SELECT
    YEAR(order_purchase_timestamp) AS order_year,
    MONTH(order_purchase_timestamp) AS order_month,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY order_year, order_month
ORDER BY order_year, order_month;

-- 2. Monthly Order Volume
SELECT
    YEAR(order_purchase_timestamp) AS order_year,
    MONTH(order_purchase_timestamp) AS order_month,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY order_year, order_month
ORDER BY order_year, order_month;

-- 3. Daily Sales Trend
SELECT
    DATE(order_purchase_timestamp) AS order_date,
    ROUND(SUM(payment_value), 2) AS daily_revenue
FROM master_ecommerce_data
GROUP BY order_date
ORDER BY order_date;

-- 4. Top 10 Highest Revenue Days
SELECT
    DATE(order_purchase_timestamp) AS order_date,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY order_date
ORDER BY total_revenue DESC
LIMIT 10;

-- 5. Weekend vs Weekday Sales
SELECT
    CASE
        WHEN DAYOFWEEK(order_purchase_timestamp) IN (1,7)
        THEN 'Weekend'
        ELSE 'Weekday'
    END AS day_type,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY day_type;

-- 6. Peak Sales Hours
SELECT
    HOUR(order_purchase_timestamp) AS order_hour,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY order_hour
ORDER BY total_orders DESC;

-- 7. Yearly Revenue Trend
SELECT
    YEAR(order_purchase_timestamp) AS order_year,
    ROUND(SUM(payment_value), 2) AS yearly_revenue
FROM master_ecommerce_data
GROUP BY order_year
ORDER BY order_year;