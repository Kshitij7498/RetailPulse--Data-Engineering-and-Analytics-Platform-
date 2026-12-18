-- 1. Top 10 products by revenue
SELECT product_name, category, units_sold, net_revenue
FROM analytics.fct_product_performance
ORDER BY net_revenue DESC
LIMIT 10;

-- 2. Monthly completed revenue
SELECT date_trunc('month', order_date)::date AS month,
       SUM(order_revenue) AS revenue,
       COUNT(*) AS completed_orders
FROM analytics.int_order_revenue
WHERE status = 'completed'
GROUP BY 1 ORDER BY 1;

-- 3. Average order value
SELECT ROUND(AVG(order_revenue), 2) AS average_order_value
FROM analytics.int_order_revenue
WHERE status = 'completed';

-- 4. Repeat customers
SELECT COUNT(*) AS repeat_customers
FROM analytics.dim_customer
WHERE completed_orders >= 2;

-- 5. Revenue by city
SELECT c.city, SUM(r.order_revenue) AS revenue
FROM analytics.dim_customer c
JOIN analytics.int_order_revenue r USING (customer_id)
WHERE r.status = 'completed'
GROUP BY c.city ORDER BY revenue DESC;

-- 6. Window function: rank products within category
SELECT category, product_name, net_revenue,
       DENSE_RANK() OVER (PARTITION BY category ORDER BY net_revenue DESC) AS category_rank
FROM analytics.fct_product_performance;
