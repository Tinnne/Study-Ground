# Write your MySQL query statement below
SELECT *
FROM patients
WHERE conditions LIKE "diab1%" OR conditions LIKE "% diab1%"
