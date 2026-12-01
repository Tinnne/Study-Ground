# Write your MySQL query statement below
WITH cte AS (
    SELECT
        *,
        id - ROW_NUMBER() OVER (ORDER BY id) AS grp
    FROM stadium
    WHERE people >= 100
)

SELECT
    id,
    visit_date,
    people
FROM (
    SELECT
        *,
        COUNT(*) OVER (PARTITION BY grp) AS cnt
    FROM cte
) AS t
WHERE cnt >= 3
ORDER BY visit_date

-- with more100 as(
--     select *, people>=100 more100
--     from stadium
-- )
-- select td.id, td.visit_date, td.people
-- from more100 td
-- left join more100 m1 on td.id = m1.id-1
-- left join more100 m2 on td.id = m2.id-2
-- left join more100 a1 on td.id = a1.id+1
-- left join more100 a2 on td.id = a2.id+2
-- where td.more100 + m1.more100 + m2.more100 = 3
--     or td.more100 + a1.more100 + a2.more100 = 3
--     or td.more100 + a1.more100 + m1.more100 = 3
