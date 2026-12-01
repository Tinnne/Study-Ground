# Write your MySQL query statement below
WITH full AS (
    SELECT DISTINCT
        pp.user_id,
        pi.category
    FROM productpurchases AS pp
    LEFT JOIN productinfo AS pi ON pp.product_id = pi.product_id
)

-- SELECT * FROM full
SELECT
    a.category AS category1,
    b.category AS category2,
    COUNT(*) AS customer_count
FROM full AS a
LEFT JOIN full AS b ON a.user_id = b.user_id
GROUP BY a.category, b.category
HAVING a.category < b.category AND customer_count >= 3
ORDER BY customer_count DESC, category1 ASC, category2 ASC
