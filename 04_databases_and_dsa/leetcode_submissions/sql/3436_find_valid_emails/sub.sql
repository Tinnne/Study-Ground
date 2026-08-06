# Write your MySQL query statement below
SELECT *
FROM users
WHERE email REGEXP "^[a-z0-9_]+@[a-zA-Z]+\\.com$"
ORDER BY user_id
