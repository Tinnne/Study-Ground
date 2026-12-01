# Write your MySQL query statement below
WITH first_pos AS (
    SELECT
        patient_id,
        MIN(test_date) AS first_positive
    FROM covid_tests
    WHERE result = 'Positive'
    GROUP BY patient_id
),

first_neg AS (
    SELECT
        ct.patient_id,
        fp.first_positive,
        MIN(ct.test_date) AS first_negative
    FROM covid_tests AS ct
    LEFT JOIN first_pos AS fp ON ct.patient_id = fp.patient_id
    WHERE ct.result = 'Negative' AND ct.test_date > fp.first_positive
    GROUP BY ct.patient_id
    HAVING fp.first_positive AND first_negative
)

SELECT
    p.patient_id,
    p.patient_name,
    p.age,
    DATEDIFF(fn.first_negative, fn.first_positive) AS recovery_time
FROM patients AS p
INNER JOIN first_neg AS fn ON p.patient_id = fn.patient_id
ORDER BY recovery_time ASC, p.patient_name ASC
