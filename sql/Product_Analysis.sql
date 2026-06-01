-- 1. Top 10 Best Selling Products
SELECT
    product_category_name,
    COUNT(order_id) AS total_orders
FROM master_ecommerce_data
GROUP BY product_category_name
ORDER BY total_orders DESC
LIMIT 10;

-- 2. Top 10 Revenue Generating Products
SELECT
    product_category_name,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY product_category_name
ORDER BY total_revenue DESC
LIMIT 10;

-- 3. Average Payment by Product Category
SELECT
    product_category_name,
    ROUND(AVG(payment_value), 2) AS avg_payment
FROM master_ecommerce_data
GROUP BY product_category_name
ORDER BY avg_payment DESC;

-- 4. Total Products Sold by Category
SELECT
    product_category_name,
    SUM(order_item_id) AS total_products_sold
FROM master_ecommerce_data
GROUP BY product_category_name
ORDER BY total_products_sold DESC;

-- 5. Low Performing Product Categories
SELECT
    product_category_name,
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM master_ecommerce_data
GROUP BY product_category_name
ORDER BY total_revenue ASC
LIMIT 10;

-- 6. Product Categories with Highest Average Order Value
SELECT
    product_category_name,
    ROUND(AVG(payment_value), 2) AS avg_order_value
FROM master_ecommerce_data
GROUP BY product_category_name
ORDER BY avg_order_value DESC
LIMIT 10;

-- 7. Most Frequently Purchased Product Categories
SELECT
    product_category_name,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM master_ecommerce_data
GROUP BY product_category_name
ORDER BY unique_customers DESC
LIMIT 10;