# Write your MySQL query statement below

WITH logins AS (
    SELECT
        player_id,
        event_date,
        LEAD(event_date) OVER (PARTITION BY player_id ORDER BY event_date) AS next_login,
        RANK() OVER (PARTITION BY player_id ORDER BY event_date) AS rnk
    FROM activity
)

SELECT
    ROUND(
        SUM(CASE WHEN DATEDIFF(next_login, event_date) = 1 THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS fraction
FROM logins
WHERE rnk = 1

-- with first_day as(
--     select *,
--     rank() over(
--         partition by player_id
--         order by event_date
--     ) rnk
--     from activity
-- )
-- select round(sum(datediff(event_date, first_date) = 1)/count(distinct a.player_id), 2) fraction
-- from activity a
-- left join(
--     select player_id, event_date first_date
--     from first_day
--     where rnk = 1
-- ) fd on a.player_id = fd.player_id
