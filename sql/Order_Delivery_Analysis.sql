-- 1. Average Delivery Time
SELECT
    ROUND(AVG(DATEDIFF(order_delivered_customer_date,
                       order_purchase_timestamp)), 2)
    AS avg_delivery_days
FROM master_ecommerce_data;

-- 2. Fastest Delivered Orders
SELECT
    order_id,
    customer_city,
    DATEDIFF(order_delivered_customer_date,
             order_purchase_timestamp) AS delivery_days
FROM master_ecommerce_data
ORDER BY delivery_days ASC
LIMIT 10;

-- 3. Slowest Delivered Orders
SELECT
    order_id,
    customer_city,
    DATEDIFF(order_delivered_customer_date,
             order_purchase_timestamp) AS delivery_days
FROM master_ecommerce_data
ORDER BY delivery_days DESC
LIMIT 10;

-- 4. Orders Delivered On Time vs Delayed
SELECT
    CASE
        WHEN order_delivered_customer_date <= order_estimated_delivery_date
        THEN 'On Time'
        ELSE 'Delayed'
    END AS delivery_status,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY delivery_status;

-- 5. Average Shipping Delay
SELECT
    ROUND(AVG(DATEDIFF(order_delivered_customer_date,
                       order_estimated_delivery_date)), 2)
    AS avg_shipping_delay
FROM master_ecommerce_data;

-- 6. States with Highest Delivery Delays
SELECT
    customer_state,
    ROUND(AVG(DATEDIFF(order_delivered_customer_date,
                       order_purchase_timestamp)), 2)
    AS avg_delivery_days
FROM master_ecommerce_data
GROUP BY customer_state
ORDER BY avg_delivery_days DESC
LIMIT 10;

-- 7. Monthly Delivery Performance
SELECT
    YEAR(order_purchase_timestamp) AS order_year,
    MONTH(order_purchase_timestamp) AS order_month,
    ROUND(AVG(DATEDIFF(order_delivered_customer_date,
                       order_purchase_timestamp)), 2)
    AS avg_delivery_days
FROM master_ecommerce_data
GROUP BY order_year, order_month
ORDER BY order_year, order_month;