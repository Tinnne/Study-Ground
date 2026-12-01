# Write your MySQL query statement below
WITH rankedsalary AS (
    SELECT
        departmentid,
        name,
        salary,
        DENSE_RANK() OVER (
            PARTITION BY departmentid
            ORDER BY salary DESC
        ) AS salaryrank
    FROM employee
)

SELECT
    d.name AS department,
    r.name AS employee,
    r.salary
FROM rankedsalary AS r
LEFT JOIN department AS d ON r.departmentid = d.id
WHERE r.salaryrank <= 3
