# Write your MySQL query statement below
select
    machine_id,
    round(sum(case activity_type when "start" then timestamp*-1 else timestamp end)/count(distinct process_id), 3) processing_time
from activity
group by machine_id
