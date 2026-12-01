# Write your MySQL query statement below
WITH dates AS (
    SELECT
        student_id,
        subject,
        score,
        exam_date,
        MIN(exam_date) OVER (PARTITION BY student_id, subject) AS min_date,
        MAX(exam_date) OVER (PARTITION BY student_id, subject) AS max_date
    FROM scores
)

SELECT
    student_id,
    subject,
    MAX(CASE WHEN exam_date = min_date THEN score END) AS first_score,
    MAX(CASE WHEN exam_date = max_date THEN score END) AS latest_score
FROM dates
GROUP BY student_id, subject
HAVING first_score < latest_score
ORDER BY student_id, subject;
