# Write your MySQL query statement below
select 
    case
        when id % 2 <> 0 and id = (select count(*) from seat) then id
        when id % 2 = 0 then id - 1
        else id + 1
        end id,
    student
from seat
order by id