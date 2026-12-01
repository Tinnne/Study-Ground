# Write your MySQL query statement below
SELECT
    activity_date AS day,
    COUNT(*) AS active_users
FROM (
    SELECT
        activity_date,
        user_id
    FROM activity
    WHERE DATEDIFF('2019-07-27', activity_date) BETWEEN 0 AND 29
    GROUP BY activity_date, user_id
) AS a
GROUP BY day
