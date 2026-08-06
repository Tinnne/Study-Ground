# Write your MySQL query statement below
select activity_date day, count(*) active_users 
from (
    select activity_date, user_id
    from activity
    where DATEDIFF('2019-07-27', activity_date) BETWEEN 0 AND 29
    group by activity_date, user_id
) a
group by day
