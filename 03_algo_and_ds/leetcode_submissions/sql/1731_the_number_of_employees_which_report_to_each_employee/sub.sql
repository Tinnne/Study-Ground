# Write your MySQL query statement below
select m.employee_id, m.name, count(s.name) reports_count, round(avg(s.age)) average_age
from employees m
left join employees s on m.employee_id = s.reports_to
group by m.employee_id
having reports_count
order by m.employee_id asc
