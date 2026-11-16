# Write your MySQL query statement below
select id, count(*) num
from (
    select requester_id id from requestaccepted
    union all
    select accepter_id id from requestaccepted
) a
group by id
order by count(*) desc
limit 1


-- select *, ifnull(num_req, 0)+ifnull(num_acc, 0) num
-- -- select requester_id id, ifnull(num_req, 0)+ifnull(num_acc, 0) num
-- from (
--     select *,
--     count(*) over(partition by requester_id) num_req
--     from requestaccepted
-- ) r
-- left join (
--     select accepter_id, count(*) num_acc
--     from requestaccepted
--     group by accepter_id
-- ) a on r.requester_id = a.accepter_id
-- order by num_req+num_acc desc
-- -- limit 1
