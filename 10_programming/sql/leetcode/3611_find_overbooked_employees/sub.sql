# Write your MySQL query statement below
WITH meet_hours AS (
    SELECT
        employee_id,
        YEARWEEK(meeting_date, 3) AS yearweeks,
        SUM(duration_hours) AS week_meeting_hours
    FROM meetings
    GROUP BY employee_id, yearweeks
    HAVING week_meeting_hours > 20
)

-- SELECT * FROM meet_hours
SELECT
    e.employee_id,
    e.employee_name,
    e.department,
    COUNT(*) AS meeting_heavy_weeks
FROM employees AS e
INNER JOIN meet_hours AS mh ON e.employee_id = mh.employee_id
GROUP BY e.employee_id
HAVING meeting_heavy_weeks > 1
ORDER BY meeting_heavy_weeks DESC, e.employee_name ASC
