# Write your MySQL query statement below
SELECT
    id,
    SUM(CASE month WHEN 'Jan' THEN revenue END) AS jan_revenue,
    SUM(CASE month WHEN 'Feb' THEN revenue END) AS feb_revenue,
    SUM(CASE month WHEN 'Mar' THEN revenue END) AS mar_revenue,
    SUM(CASE month WHEN 'Apr' THEN revenue END) AS apr_revenue,
    SUM(CASE month WHEN 'May' THEN revenue END) AS may_revenue,
    SUM(CASE month WHEN 'Jun' THEN revenue END) AS jun_revenue,
    SUM(CASE month WHEN 'Jul' THEN revenue END) AS jul_revenue,
    SUM(CASE month WHEN 'Aug' THEN revenue END) AS aug_revenue,
    SUM(CASE month WHEN 'Sep' THEN revenue END) AS sep_revenue,
    SUM(CASE month WHEN 'Oct' THEN revenue END) AS oct_revenue,
    SUM(CASE month WHEN 'Nov' THEN revenue END) AS nov_revenue,
    SUM(CASE month WHEN 'Dec' THEN revenue END) AS dec_revenue
FROM department
GROUP BY id
