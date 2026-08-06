# Write your MySQL query statement below
WITH full AS (
    SELECT pp.user_id, pp.product_id, pi.category 
    FROM productpurchases pp
    LEFT JOIN productinfo pi on pp.product_id = pi.product_id
)
SELECT
    a.product_id AS product1_id,
    b.product_id AS product2_id,
    a.category AS product1_category,
    b.category AS product2_category,
    count(*) customer_count
FROM full a
LEFT JOIN full b on a.user_id = b.user_id
GROUP BY a.product_id, b.product_id
HAVING a.product_id<b.product_id AND customer_count >= 3
ORDER BY customer_count DESC, product1_id ASC, product2_id ASC