# Write your MySQL query statement below
WITH cte AS (
    SELECT
        p.product_id,
        p.price,
        u.units
    FROM prices AS p
    LEFT JOIN
        unitssold AS u
        ON u.purchase_date BETWEEN p.start_date AND p.end_date AND p.product_id = u.product_id
)

SELECT
    product_id,
    ROUND(COALESCE(SUM(price * units) / SUM(units), 0), 2) AS average_price
FROM cte
GROUP BY product_id
