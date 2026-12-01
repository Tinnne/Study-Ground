# Write your MySQL query statement below
WITH full AS (
    SELECT
        pp.user_id,
        pp.product_id,
        pi.category
    FROM productpurchases AS pp
    LEFT JOIN productinfo AS pi ON pp.product_id = pi.product_id
)

SELECT
    a.product_id AS product1_id,
    b.product_id AS product2_id,
    a.category AS product1_category,
    b.category AS product2_category,
    COUNT(*) AS customer_count
FROM full AS a
LEFT JOIN full AS b ON a.user_id = b.user_id
GROUP BY a.product_id, b.product_id
HAVING a.product_id < b.product_id AND customer_count >= 3
ORDER BY customer_count DESC, product1_id ASC, product2_id ASC
