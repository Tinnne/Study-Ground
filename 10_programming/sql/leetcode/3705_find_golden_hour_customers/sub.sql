# Write your MySQL query statement below
SELECT
    customer_id,
    COUNT(*) AS total_orders,
    ROUND(
        AVG(
            (HOUR(order_timestamp) > 10 AND HOUR(order_timestamp) < 14)
            OR (HOUR(order_timestamp) > 17 AND HOUR(order_timestamp) < 21)
        ) * 100
    ) AS peak_hour_percentage,
    ROUND(AVG(order_rating), 2) AS average_rating
FROM restaurant_orders
GROUP BY customer_id
HAVING
    total_orders >= 3
    AND peak_hour_percentage >= 60
    AND AVG(order_rating) >= 4
    AND AVG(order_rating IS NOT NULL) >= 0.5
ORDER BY average_rating DESC, customer_id DESC
