# Write your MySQL query statement below
WITH full AS (
    SELECT DISTINCT pp.user_id, pi.category 
    FROM productpurchases pp
    LEFT JOIN productinfo pi on pp.product_id = pi.product_id
)
-- SELECT * FROM full
SELECT
    a.category AS category1,
    b.category AS category2,
    count(*) customer_count
FROM full a
LEFT JOIN full b on a.user_id = b.user_id
GROUP BY a.category, b.category
HAVING a.category<b.category AND customer_count >= 3
ORDER BY customer_count DESC, category1 ASC, category2 ASC