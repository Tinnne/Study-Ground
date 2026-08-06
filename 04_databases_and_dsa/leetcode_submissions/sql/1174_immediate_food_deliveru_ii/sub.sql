# Write your MySQL query statement below
WITH RankedOrders AS (
    SELECT 
        order_date, 
        customer_pref_delivery_date,
        ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) as rn
    FROM delivery
)
SELECT 
    ROUND(AVG(order_date = customer_pref_delivery_date) * 100, 2) AS immediate_percentage
FROM RankedOrders
WHERE rn = 1;