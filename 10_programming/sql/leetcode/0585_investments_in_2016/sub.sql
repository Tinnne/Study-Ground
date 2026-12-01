# Write your MySQL query statement below
SELECT ROUND(SUM(tiv_2016), 2) AS tiv_2016
FROM (
    SELECT
        tiv_2016,
        COUNT(*) OVER (PARTITION BY tiv_2015) AS cnt_tiv,
        COUNT(*) OVER (PARTITION BY lat, lon) AS cnt_loc
    FROM insurance
) AS t
WHERE cnt_tiv > 1 AND cnt_loc = 1;

-- select round(sum(tiv_2016), 2) tiv_2016
-- from insurance
-- where
--     (lat, lon) in (select lat, lon from insurance group by lat, lon having count(*)=1)
--     and
--     tiv_2015 in (select tiv_2015 from insurance group by tiv_2015 having count(*)>1)
