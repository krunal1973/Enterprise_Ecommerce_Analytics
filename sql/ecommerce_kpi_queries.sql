USE ecommerce_analytics;

SELECT
    ROUND(SUM(payment_value), 2) AS total_revenue,
    COUNT(order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    ROUND(AVG(payment_value), 2) AS avg_order_value
FROM master_ecommerce_data;