# Write your MySQL query statement below
select d.name Department, e.name Employee, e.salary Salary
from employee e
left join department d on e.departmentId = d.id
where (e.departmentId, e.salary) in (
    select departmentId, max(salary) as salary
    from employee
    group by departmentId
)
