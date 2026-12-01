# Write your MySQL query statement below
SELECT *
FROM Users
WHERE REGEXP_LIKE(Mail, '^[a-zA-Z][a-zA-Z0-9_.-]*@leetcode\\.com$', 'c');
