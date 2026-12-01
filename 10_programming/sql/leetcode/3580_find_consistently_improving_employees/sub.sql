# Write your MySQL query statement below
WITH ranked AS (
    SELECT
        employee_id,
        rating,
        RANK() OVER (PARTITION BY employee_id ORDER BY review_date DESC) AS rnk
    FROM performance_reviews
),

days AS (
    SELECT
        employee_id,
        MAX(CASE WHEN rnk = 1 THEN rating END) AS day1,
        MAX(CASE WHEN rnk = 2 THEN rating END) AS day2,
        MAX(CASE WHEN rnk = 3 THEN rating END) AS day3
    FROM ranked
    WHERE rnk <= 3
    GROUP BY employee_id
)

SELECT
    d.employee_id,
    e.name,
    d.day1 - d.day3 AS improvement_score
FROM days AS d
INNER JOIN employees AS e ON d.employee_id = e.employee_id
WHERE d.day1 > d.day2 AND d.day2 > d.day3
ORDER BY improvement_score DESC, e.name ASC
