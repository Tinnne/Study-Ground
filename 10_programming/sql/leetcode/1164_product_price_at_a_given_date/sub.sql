# Write your MySQL query statement below

SELECT
    product_id,
    new_price AS price
FROM products
WHERE (product_id, change_date) IN (
    SELECT
        product_id,
        MAX(change_date) AS change_date
    FROM products
    WHERE change_date <= "2019-08-16"
    GROUP BY product_id
)
UNION ALL
SELECT
    product_id,
    10 AS price
FROM products
GROUP BY product_id
HAVING MIN(change_date) > "2019-08-16"

-- SELECT
--     product_id,
--     MAX(price) AS price
-- FROM (
--     SELECT
--         p.product_id,
--         CASE
--             WHEN p.change_date = a.last_date THEN p.new_price
--             WHEN ISNULL(a.last_date) THEN 10
--         END AS price
--     FROM products AS p
--     LEFT JOIN (
--         SELECT
--             product_id,
--             MAX(change_date) AS last_date
--         FROM products
--         WHERE change_date <= "2019-08-16"
--         GROUP BY product_id
--     ) AS a ON p.product_id = a.product_id
-- ) AS b
-- WHERE NOT ISNULL(price)
-- GROUP BY product_id
