# Write your MySQL query statement below
with cr as (
    select
        user_id, 
        round(sum(case action when "confirmed" then 1 else 0 end)/count(*), 2) confirmation_rate
    from confirmations
    group by user_id
)
select s.user_id, ifnull(c.confirmation_rate, 0) confirmation_rate  
from signups s
left join cr c on s.user_id = c.user_id