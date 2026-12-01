# Write your MySQL query statement below
SELECT
    id,
    COUNT(*) AS num
FROM (
    SELECT requester_id AS id FROM requestaccepted
    UNION ALL
    SELECT accepter_id AS id FROM requestaccepted
) AS a
GROUP BY id
ORDER BY COUNT(*) DESC
LIMIT 1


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
