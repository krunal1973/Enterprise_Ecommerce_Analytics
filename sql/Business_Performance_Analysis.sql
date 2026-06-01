-- 1. Total Revenue, Orders and Customers
SELECT
    ROUND(SUM(payment_value), 2) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers
FROM master_ecommerce_data;

-- 2. Average Revenue Per Customer
SELECT
    ROUND(
        SUM(payment_value) /
        COUNT(DISTINCT customer_id),
    2) AS avg_revenue_per_customer
FROM master_ecommerce_data;

-- 3. Average Revenue Per Order
SELECT
    ROUND(
        SUM(payment_value) /
        COUNT(DISTINCT order_id),
    2) AS avg_revenue_per_order
FROM master_ecommerce_data;

-- 4. Monthly Business Growth
SELECT
    YEAR(order_purchase_timestamp) AS order_year,
    MONTH(order_purchase_timestamp) AS order_month,
    ROUND(SUM(payment_value), 2) AS monthly_revenue
FROM master_ecommerce_data
GROUP BY order_year, order_month
ORDER BY order_year, order_month;

-- 5. Top Revenue Generating States
SELECT
    customer_state,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY customer_state
ORDER BY total_revenue DESC
LIMIT 10;

-- 6. Revenue Contribution by Product Category
SELECT
    product_category_name,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY product_category_name
ORDER BY total_revenue DESC;

-- 7. Customer Retention Indicator
SELECT
    ROUND(
        COUNT(DISTINCT CASE
            WHEN order_count > 1 THEN customer_id
        END) * 100.0 /
        COUNT(DISTINCT customer_id),
    2) AS repeat_customer_percentage
FROM (
    SELECT
        customer_id,
        COUNT(order_id) AS order_count
    FROM master_ecommerce_data
    GROUP BY customer_id
) AS customer_orders;