-- 1. Overall Business Summary
SELECT
    ROUND(SUM(payment_value), 2) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    ROUND(AVG(payment_value), 2) AS avg_order_value
FROM master_ecommerce_data;

-- 2. Top 5 Revenue Generating Product Categories
SELECT
    product_category_name,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY product_category_name
ORDER BY total_revenue DESC
LIMIT 5;

-- 3. Top 5 States by Revenue
SELECT
    customer_state,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY customer_state
ORDER BY total_revenue DESC
LIMIT 5;

-- 4. Monthly Revenue and Orders
SELECT
    YEAR(order_purchase_timestamp) AS order_year,
    MONTH(order_purchase_timestamp) AS order_month,
    ROUND(SUM(payment_value), 2) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY order_year, order_month
ORDER BY order_year, order_month;

-- 5. Delivery Performance Summary
SELECT
    ROUND(AVG(DATEDIFF(order_delivered_customer_date,
                       order_purchase_timestamp)), 2)
    AS avg_delivery_days,

    ROUND(AVG(DATEDIFF(order_delivered_customer_date,
                       order_estimated_delivery_date)), 2)
    AS avg_delay_days
FROM master_ecommerce_data;

-- 6. Payment Method Distribution
SELECT
    payment_type,
    COUNT(order_id) AS total_orders,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY payment_type
ORDER BY total_orders DESC;

-- 7. Customer Segmentation Summary
SELECT
    CASE
        WHEN total_spent >= 5000 THEN 'High Value'
        WHEN total_spent >= 2000 THEN 'Medium Value'
        ELSE 'Low Value'
    END AS customer_segment,
    COUNT(*) AS total_customers
FROM (
    SELECT
        customer_id,
        SUM(payment_value) AS total_spent
    FROM master_ecommerce_data
    GROUP BY customer_id
) AS customer_segments
GROUP BY customer_segment;