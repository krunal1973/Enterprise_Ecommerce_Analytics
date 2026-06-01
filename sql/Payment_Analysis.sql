-- 1. Payment Method Usage
SELECT
    payment_type,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY payment_type
ORDER BY total_orders DESC;

-- 2. Revenue by Payment Method
SELECT
    payment_type,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY payment_type
ORDER BY total_revenue DESC;

-- 3. Average Payment Value by Payment Type
SELECT
    payment_type,
    ROUND(AVG(payment_value), 2) AS avg_payment
FROM master_ecommerce_data
GROUP BY payment_type
ORDER BY avg_payment DESC;

-- 4. Installment Analysis
SELECT
    payment_installments,
    COUNT(order_id) AS total_orders,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY payment_installments
ORDER BY payment_installments;

-- 5. Most Preferred Payment Method
SELECT
    payment_type,
    COUNT(*) AS usage_count
FROM master_ecommerce_data
GROUP BY payment_type
ORDER BY usage_count DESC
LIMIT 1;

-- 6. Highest Revenue Payment Method
SELECT
    payment_type,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY payment_type
ORDER BY total_revenue DESC
LIMIT 1;

-- 7. Percentage Contribution by Payment Type
SELECT
    payment_type,
    ROUND(SUM(payment_value) * 100 /
    (SELECT SUM(payment_value)
     FROM master_ecommerce_data), 2) AS revenue_percentage
FROM master_ecommerce_data
GROUP BY payment_type
ORDER BY revenue_percentage DESC;