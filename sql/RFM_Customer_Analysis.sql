-- 1. Recency Analysis
SELECT
    customer_id,
    MAX(order_purchase_timestamp) AS last_purchase_date,
    DATEDIFF(MAX(order_purchase_timestamp),
             MIN(order_purchase_timestamp)) AS customer_lifetime_days
FROM master_ecommerce_data
GROUP BY customer_id;

-- 2. Frequency Analysis
SELECT
    customer_id,
    COUNT(DISTINCT order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY customer_id
ORDER BY total_orders DESC;

-- 3. Monetary Analysis
SELECT
    customer_id,
    ROUND(SUM(payment_value), 2) AS total_spent
FROM master_ecommerce_data
GROUP BY customer_id
ORDER BY total_spent DESC;

-- 4. Complete RFM Metrics
SELECT
    customer_id,

    DATEDIFF(
        (SELECT MAX(order_purchase_timestamp)
         FROM master_ecommerce_data),
        MAX(order_purchase_timestamp)
    ) AS recency_days,

    COUNT(DISTINCT order_id) AS frequency,

    ROUND(SUM(payment_value), 2) AS monetary_value

FROM master_ecommerce_data
GROUP BY customer_id
ORDER BY monetary_value DESC;

-- 5. High Value Customers
SELECT
    customer_id,
    ROUND(SUM(payment_value), 2) AS total_spent,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY customer_id
HAVING total_spent > 5000
ORDER BY total_spent DESC;

-- 6. Loyal Customers
SELECT
    customer_id,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY customer_id
HAVING total_orders > 5
ORDER BY total_orders DESC;

-- 7. At-Risk Customers
SELECT
    customer_id,
    MAX(order_purchase_timestamp) AS last_purchase
FROM master_ecommerce_data
GROUP BY customer_id
HAVING last_purchase < '2018-01-01';