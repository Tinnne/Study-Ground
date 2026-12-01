# Write your MySQL query statement below
WITH cte AS (
    SELECT
        visited_on,
        SUM(amount) AS sum_amt
    FROM customer
    GROUP BY visited_on
)

SELECT
    visited_on,
    amount,
    ROUND(amount / 7, 2) AS average_amount
FROM (
    SELECT
        visited_on,
        ROW_NUMBER() OVER (ORDER BY visited_on) AS rn,
        SUM(sum_amt) OVER (ORDER BY visited_on ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS amount
    FROM cte
) AS a
WHERE rn >= 7
