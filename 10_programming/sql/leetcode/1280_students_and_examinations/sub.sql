# Write your MySQL query statement below
SELECT
    s.student_id,
    s.student_name,
    su.subject_name,
    COUNT(e.subject_name) AS attended_exams
FROM students AS s
CROSS JOIN subjects AS su
LEFT JOIN examinations AS e ON (s.student_id, su.subject_name) = (e.student_id, e.subject_name)
GROUP BY s.student_id, su.subject_name
ORDER BY student_id, subject_name
