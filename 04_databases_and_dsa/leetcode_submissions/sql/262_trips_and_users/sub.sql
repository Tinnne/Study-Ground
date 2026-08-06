# Write your MySQL query statement below
select 
    request_at day, 
    round(sum(status != "completed") / count(*), 2) 'Cancellation Rate'
from trips
where 
    client_id not in (select users_id from users where banned = "Yes")
    and driver_id not in (select users_id from users where banned = "Yes")
    and request_at between '2013-10-01' and '2013-10-03' 
group by request_at