# Write your MySQL query statement below
WITH RECURSIVE hierarchy AS (
    SELECT 
        employee_id,
        employee_name,
        manager_id,
        1 AS level
    FROM employees
    WHERE manager_id IS NULL

    UNION ALL

    SELECT 
        e.employee_id,
        e.employee_name,
        e.manager_id, 
        h.level+1
    FROM employees e
    INNER JOIN hierarchy h on e.manager_id = h.employee_id
), full as (
    SELECT
        h.employee_id,
        h.employee_name, 
        h.manager_id, 
        h.salary,
        e.employee_id staff_id,
        e.employee_name staff_name,
        e.salary staff_salary
    FROM employees h
    LEFT JOIN employees e on h.employee_id = e.manager_id

    UNION ALL

)
SELECT * FROM full
-- SELECT 
--     employee_id, 
--     employee_name, 
--     SUM(staff_salary IS NOT NULL) AS team_size, 
--     salary+IFNULL(SUM(staff_salary), 0) AS budget
-- FROM full
-- GROUP BY employee_id



-- teams AS (
--     SELECT employee_id, employee_name, manager_id, level, NULL AS staff_id, salary AS budget
--     FROM hierarchy
--     WHERE employee_id NOT IN (SELECT DISTINCT manager_id FROM employees WHERE manager_id IS NOT NULL)

--     UNION ALL

--     SELECT h.employee_id, h.employee_name, h.manager_id, h.level, t.employee_name AS staff_id, t.budget
--     from hierarchy h
--     inner join teams t on h.employee_id = t.manager_id
-- )




