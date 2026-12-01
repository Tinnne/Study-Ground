# Write your MySQL query statement below
WITH o AS (
    SELECT customerid
    FROM orders
    GROUP BY customerid
)

SELECT name AS customers
FROM customers AS c
LEFT JOIN o ON c.id = o.customerid
WHERE o.customerid IS null
