-- 1. Total Records
SELECT
    COUNT(*) AS total_records
FROM master_ecommerce_data;

-- 2. Null Value Check
SELECT
    SUM(CASE WHEN customer_id IS NULL THEN 1 ELSE 0 END) AS null_customer_ids,
    SUM(CASE WHEN order_id IS NULL THEN 1 ELSE 0 END) AS null_order_ids,
    SUM(CASE WHEN payment_value IS NULL THEN 1 ELSE 0 END) AS null_payment_values
FROM master_ecommerce_data;

-- 3. Duplicate Order Check
SELECT
    order_id,
    COUNT(*) AS duplicate_count
FROM master_ecommerce_data
GROUP BY order_id
HAVING COUNT(*) > 1;

-- 4. Negative or Invalid Payments
SELECT
    *
FROM master_ecommerce_data
WHERE payment_value <= 0;

-- 5. Orders Without Delivery Date
SELECT
    COUNT(*) AS undelivered_orders
FROM master_ecommerce_data
WHERE order_delivered_customer_date IS NULL;

-- 6. Revenue Validation
SELECT
    ROUND(SUM(payment_value), 2) AS total_revenue,
    ROUND(AVG(payment_value), 2) AS avg_payment,
    MAX(payment_value) AS highest_payment,
    MIN(payment_value) AS lowest_payment
FROM master_ecommerce_data;

-- 7. Date Range Validation
SELECT
    MIN(order_purchase_timestamp) AS first_order_date,
    MAX(order_purchase_timestamp) AS last_order_date
FROM master_ecommerce_data;