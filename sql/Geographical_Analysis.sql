-- 1. Top 10 States by Revenue
SELECT
    customer_state,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY customer_state
ORDER BY total_revenue DESC
LIMIT 10;

-- 2. Top 10 Cities by Revenue
SELECT
    customer_city,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY customer_city
ORDER BY total_revenue DESC
LIMIT 10;

-- 3. Total Orders by State
SELECT
    customer_state,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY customer_state
ORDER BY total_orders DESC;

-- 4. Average Order Value by State
SELECT
    customer_state,
    ROUND(AVG(payment_value), 2) AS avg_order_value
FROM master_ecommerce_data
GROUP BY customer_state
ORDER BY avg_order_value DESC;

-- 5. Unique Customers by State
SELECT
    customer_state,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM master_ecommerce_data
GROUP BY customer_state
ORDER BY unique_customers DESC;

-- 6. Top Performing Cities by Orders
SELECT
    customer_city,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY customer_city
ORDER BY total_orders DESC
LIMIT 10;

-- 7. Revenue Percentage Contribution by State
SELECT
    customer_state,
    ROUND(
        SUM(payment_value) * 100 /
        (SELECT SUM(payment_value)
         FROM master_ecommerce_data),
    2) AS revenue_percentage
FROM master_ecommerce_data
GROUP BY customer_state
ORDER BY revenue_percentage DESC;