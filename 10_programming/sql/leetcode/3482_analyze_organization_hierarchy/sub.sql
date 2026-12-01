# Write your MySQL query statement below
WITH RECURSIVE hierarchy AS (
    SELECT
        employee_id,
        employee_name,
        manager_id,
        1 AS emp_level
    FROM employees
    WHERE manager_id IS NULL

    UNION ALL

    SELECT
        e.employee_id,
        e.employee_name,
        e.manager_id,
        h.emp_level + 1 AS emp_level
    FROM employees AS e
    INNER JOIN hierarchy AS h ON e.manager_id = h.employee_id
),

full AS (
    SELECT
        h.employee_id,
        h.employee_name,
        h.manager_id,
        h.salary,
        e.employee_id AS staff_id,
        e.employee_name AS staff_name,
        e.salary AS staff_salary
    FROM employees AS h
    LEFT JOIN employees AS e ON h.employee_id = e.manager_id

    -- UNION ALL

)

-- SELECT * FROM full
SELECT
    employee_id,
    employee_name,
    SUM(staff_salary IS NOT NULL) AS team_size,
    salary + COALESCE(SUM(staff_salary), 0) AS budget
FROM full
GROUP BY employee_id


-- teams AS (
--     SELECT employee_id, employee_name, manager_id, emp_level, NULL AS staff_id, salary AS budget
--     FROM hierarchy
--     WHERE employee_id NOT IN (SELECT DISTINCT manager_id FROM employees WHERE manager_id IS NOT NULL)

--     UNION ALL

--     SELECT h.employee_id, h.employee_name, h.manager_id, h.emp_level, t.employee_name AS staff_id, t.budget
--     from hierarchy h
--     inner join teams t on h.employee_id = t.manager_id
-- )
