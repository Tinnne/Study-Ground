# Write your MySQL query statement below
WITH ranked AS (
    SELECT
        *,
        RANK() OVER (PARTITION BY user_id ORDER BY completion_date ASC) AS rnk
    FROM course_completions
),

top_performers AS (
    SELECT user_id
    FROM course_completions
    GROUP BY user_id
    HAVING COUNT(*) >= 5 AND AVG(course_rating) >= 4
)

SELECT
    a.course_name AS first_course,
    b.course_name AS second_course,
    COUNT(*) AS transition_count
FROM ranked AS a
INNER JOIN top_performers AS t ON a.user_id = t.user_id
LEFT JOIN ranked AS b ON (a.user_id, a.rnk) = (b.user_id, b.rnk - 1)
WHERE b.course_name IS NOT NULL
GROUP BY first_course, second_course
ORDER BY transition_count DESC, first_course ASC, second_course ASC
