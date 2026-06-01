-- 1. Total Unique Customers
SELECT
    COUNT(DISTINCT customer_id) AS total_customers
FROM master_ecommerce_data;

-- 2. Top 10 High Value Customers
SELECT
    customer_id,
    ROUND(SUM(payment_value), 2) AS total_spent,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;

-- 3. Average Customer Spending
SELECT
    ROUND(AVG(customer_total), 2) AS avg_customer_spending
FROM (
    SELECT
        customer_id,
        SUM(payment_value) AS customer_total
    FROM master_ecommerce_data
    GROUP BY customer_id
) AS customer_spending;

-- 4. Repeat Customers
SELECT
    COUNT(*) AS repeat_customers
FROM (
    SELECT
        customer_id
    FROM master_ecommerce_data
    GROUP BY customer_id
    HAVING COUNT(order_id) > 1
) AS repeat_customer_list;

-- 5. One-Time Customers
SELECT
    COUNT(*) AS one_time_customers
FROM (
    SELECT
        customer_id
    FROM master_ecommerce_data
    GROUP BY customer_id
    HAVING COUNT(order_id) = 1
) AS one_time_customer_list;

-- 6. Customer Segmentation by Spending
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

-- 7. Top Customers by Order Frequency
SELECT
    customer_id,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY customer_id
ORDER BY total_orders DESC
LIMIT 10;