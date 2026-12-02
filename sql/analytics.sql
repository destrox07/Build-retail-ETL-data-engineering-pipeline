-- 1. Total revenue
SELECT
    SUM(quantity * unit_price) AS total_revenue
FROM sales;


-- 2. Revenue by category
SELECT
    category,
    SUM(quantity * unit_price) AS total_revenue
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;


-- 3. Monthly revenue
SELECT
    DATE_TRUNC('month', date) AS month,
    SUM(quantity * unit_price) AS monthly_revenue
FROM sales
GROUP BY DATE_TRUNC('month', date)
ORDER BY month;
