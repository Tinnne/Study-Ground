# Write your MySQL query statement below
SELECT
    request_at AS day,
    ROUND(SUM(status != "completed") / COUNT(*), 2) AS 'Cancellation Rate'
FROM trips
WHERE
    client_id NOT IN (
        SELECT users_id FROM users
        WHERE banned = "Yes"
    )
    AND driver_id NOT IN (
        SELECT users_id FROM users
        WHERE banned = "Yes"
    )
    AND request_at BETWEEN "2013-10-01" AND "2013-10-03"
GROUP BY request_at
