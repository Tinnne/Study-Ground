# Write your MySQL query statement below

with logins as(
    select 
        player_id,
        event_date,
        lead(event_date) over(partition by player_id order by event_date) next_login,
        rank() over(partition by player_id order by event_date) rnk
    from activity
)
select round(
    sum(case when datediff(next_login, event_date) = 1 then 1 else 0 end)
    /count(*)
    , 2
    ) fraction
from logins
where rnk=1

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