# Write your MySQL query statement below
SELECT
    student,
    CASE
        WHEN id % 2 <> 0 AND id = (SELECT COUNT(*) FROM seat) THEN id
        WHEN id % 2 = 0 THEN id - 1
        ELSE id + 1
    END AS id
FROM seat
ORDER BY id
