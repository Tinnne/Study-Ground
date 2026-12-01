# Write your MySQL query statement below
WITH cte AS (
    SELECT
        person_name,
        SUM(weight) OVER (ORDER BY turn) AS cum_weight
    FROM queue
)

SELECT person_name
FROM cte
WHERE cum_weight <= 1000
ORDER BY cum_weight DESC
LIMIT 1
