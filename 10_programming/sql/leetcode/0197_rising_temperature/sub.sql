# Write your MySQL query statement below
SELECT t.id
FROM weather AS t
LEFT JOIN weather AS y ON DATEDIFF(t.recorddate, y.recorddate) = 1
WHERE t.temperature > y.temperature
