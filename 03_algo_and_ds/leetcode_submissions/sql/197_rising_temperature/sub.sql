# Write your MySQL query statement below
select t.id Id
from weather t
left join weather y on datediff(t.recorddate, y.recorddate) = 1
where t.temperature > y.temperature
