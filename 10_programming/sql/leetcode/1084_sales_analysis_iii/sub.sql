# Write your MySQL query statement below
SELECT
    product_id,
    product_name
FROM (
    SELECT
        s.product_id,
        p.product_name,
        MIN(sale_date) AS min_date,
        MAX(sale_date) AS max_date
    FROM sales AS s
    LEFT JOIN product AS p ON s.product_id = p.product_id
    GROUP BY product_id
) AS a
WHERE
    min_date BETWEEN "2019-01-01" AND "2019-03-31"
    AND max_date BETWEEN "2019-01-01" AND "2019-03-31"
