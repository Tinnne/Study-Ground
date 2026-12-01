# Write your MySQL query statement below
WITH min_max_price AS (
    SELECT
        store_id,
        MIN(price) AS min_price,
        MAX(price) AS max_price
    FROM inventory
    GROUP BY store_id
)

SELECT
    i.store_id,
    s.store_name,
    s.location,
    MAX(CASE WHEN i.price = mm.max_price THEN i.product_name END) AS most_exp_product,
    MAX(CASE WHEN i.price = mm.min_price THEN i.product_name END) AS cheapest_product,
    ROUND(
        MAX(CASE WHEN i.price = mm.min_price THEN i.quantity END)
        / MAX(CASE WHEN i.price = mm.max_price THEN i.quantity END),
        2
    ) AS imbalance_ratio
FROM inventory AS i
INNER JOIN min_max_price AS mm ON i.store_id = mm.store_id
INNER JOIN stores AS s ON i.store_id = s.store_id
GROUP BY i.store_id
HAVING COUNT(*) >= 3 AND imbalance_ratio > 1
ORDER BY imbalance_ratio DESC, s.store_name ASC
