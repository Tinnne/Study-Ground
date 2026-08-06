# Write your MySQL query statement below
WITH merged AS (
    SELECT 
        CASE 
            WHEN MONTH(s.sale_date) IN (1, 2, 12) THEN "Winter"
            WHEN MONTH(s.sale_date) IN (3, 4, 5) THEN "Spring"
            WHEN MONTH(s.sale_date) IN (6, 7, 8) THEN "Summer"
            WHEN MONTH(s.sale_date) IN (9, 10, 11) THEN "Fall"
            END AS season,
        p.category,
        SUM(s.quantity) AS total_quantity,
        SUM(s.quantity * s.price) AS total_revenue
    FROM sales s
    LEFT JOIN products p on s.product_id = p.product_id
    GROUP BY season, category
)
SELECT season, category, total_quantity, total_revenue
FROM(SELECT *, RANK() OVER(PARTITION BY season ORDER BY total_quantity DESC, total_revenue DESC) rnk FROM merged) a
WHERE 