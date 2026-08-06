# Write your MySQL query statement below
with rankedsalary as(
    select 
        departmentid, 
        name,
        salary,
        dense_rank() over(
            partition by departmentid
            order by salary desc
        ) as salaryrank
    from employee
)
select d.name Department, r.name Employee, r.salary Salary
from rankedsalary r
left join department d on r.departmentid = d.id
where r.salaryrank <=3