-- 1. Customer Lifetime Value (CLV)
SELECT
    customer_id,
    ROUND(SUM(payment_value), 2) AS customer_lifetime_value
FROM master_ecommerce_data
GROUP BY customer_id
ORDER BY customer_lifetime_value DESC
LIMIT 10;

-- 2. Revenue Contribution by Top Customers
SELECT
    customer_id,
    ROUND(SUM(payment_value), 2) AS total_spent,
    ROUND(
        SUM(payment_value) * 100 /
        (SELECT SUM(payment_value)
         FROM master_ecommerce_data),
    2) AS revenue_percentage
FROM master_ecommerce_data
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;

-- 3. Monthly Active Customers
SELECT
    YEAR(order_purchase_timestamp) AS order_year,
    MONTH(order_purchase_timestamp) AS order_month,
    COUNT(DISTINCT customer_id) AS active_customers
FROM master_ecommerce_data
GROUP BY order_year, order_month
ORDER BY order_year, order_month;

-- 4. Average Orders Per Customer
SELECT
    ROUND(
        COUNT(DISTINCT order_id) * 1.0 /
        COUNT(DISTINCT customer_id),
    2) AS avg_orders_per_customer
FROM master_ecommerce_data;

-- 5. Revenue by Day Name
SELECT
    DAYNAME(order_purchase_timestamp) AS day_name,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY day_name
ORDER BY total_revenue DESC;

-- 6. Peak Shopping Months
SELECT
    MONTHNAME(order_purchase_timestamp) AS month_name,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY month_name
ORDER BY total_orders DESC;

-- 7. Customer Purchase Behavior
SELECT
    CASE
        WHEN order_count = 1 THEN 'One-Time Buyer'
        WHEN order_count BETWEEN 2 AND 5 THEN 'Regular Buyer'
        ELSE 'Loyal Buyer'
    END AS customer_type,
    COUNT(*) AS total_customers
FROM (
    SELECT
        customer_id,
        COUNT(order_id) AS order_count
    FROM master_ecommerce_data
    GROUP BY customer_id
) AS customer_behavior
GROUP BY customer_type;