# Write your MySQL query statement below
WITH cr AS (
    SELECT
        user_id,
        ROUND(SUM(CASE action WHEN "confirmed" THEN 1 ELSE 0 END) / COUNT(*), 2)
            AS confirmation_rate
    FROM confirmations
    GROUP BY user_id
)

SELECT
    s.user_id,
    COALESCE(c.confirmation_rate, 0) AS confirmation_rate
FROM signups AS s
LEFT JOIN cr AS c ON s.user_id = c.user_id
