# Write your MySQL query statement below
SELECT
    m.employee_id,
    m.name,
    COUNT(s.name) AS reports_count,
    ROUND(AVG(s.age)) AS average_age
FROM employees AS m
LEFT JOIN employees AS s ON m.employee_id = s.reports_to
GROUP BY m.employee_id
HAVING reports_count
ORDER BY m.employee_id ASC
