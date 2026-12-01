# Write your MySQL query statement below
SELECT s.name AS employee
FROM employee AS s
LEFT JOIN employee AS m ON s.managerid = m.id
WHERE s.salary > m.salary
