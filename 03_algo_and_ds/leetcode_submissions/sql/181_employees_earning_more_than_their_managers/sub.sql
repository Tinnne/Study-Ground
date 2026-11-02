# Write your MySQL query statement below
select s.name as employee
from employee s
left join employee m on s.managerId = m.id
where s.salary > m.salary
