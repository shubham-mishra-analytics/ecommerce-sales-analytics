-- QUERY: 1. Overall Business KPIs
SELECT
    COUNT(order_id) AS total_orders,
    SUM(quantity) AS total_units_sold,
    ROUND(SUM(total_revenue), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) * 100.0 / SUM(total_revenue), 2) AS profit_margin_pct
FROM orders;

-- QUERY: 2. Revenue & Profit by Product Category
SELECT
    p.category,
    COUNT(o.order_id) AS total_orders,
    SUM(o.quantity) AS units_sold,
    ROUND(SUM(o.total_revenue), 2) AS revenue,
    ROUND(SUM(o.profit), 2) AS profit
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;

-- QUERY: 3. Monthly Revenue & Profit Trend
SELECT
    order_month,
    COUNT(order_id) AS orders_count,
    ROUND(SUM(total_revenue), 2) AS monthly_revenue,
    ROUND(SUM(profit), 2) AS monthly_profit
FROM orders
GROUP BY order_month
ORDER BY order_month;

-- QUERY: 4. Top 5 Customers by Total Spend
SELECT
    c.customer_id,
    c.customer_name,
    c.city,
    COUNT(o.order_id) AS total_orders,
    ROUND(SUM(o.total_revenue), 2) AS total_spent
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name, c.city
ORDER BY total_spent DESC
LIMIT 5;

-- QUERY: 5. City-wise Sales & Performance Tier
SELECT
    c.city,
    COUNT(o.order_id) AS orders_count,
    ROUND(SUM(o.total_revenue), 2) AS revenue,
    CASE
        WHEN SUM(o.total_revenue) >= 280000 THEN 'High Value'
        WHEN SUM(o.total_revenue) >= 220000 THEN 'Medium Value'
        ELSE 'Growing'
    END AS city_tier
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.city
ORDER BY revenue DESC;

-- QUERY: 6. Best-Selling Product in Each Category (CTE + Window Function)
WITH product_sales AS (
    SELECT
        p.category,
        p.product_name,
        ROUND(SUM(o.total_revenue), 2) AS revenue,
        RANK() OVER (
            PARTITION BY p.category
            ORDER BY SUM(o.total_revenue) DESC
        ) AS category_rank
    FROM orders o
    JOIN products p ON o.product_id = p.product_id
    GROUP BY p.category, p.product_name
)
SELECT category, product_name, revenue
FROM product_sales
WHERE category_rank = 1
ORDER BY revenue DESC;