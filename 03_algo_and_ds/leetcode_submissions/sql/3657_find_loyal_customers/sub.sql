# Write your MySQL query statement below
WITH preprocess AS (
    SELECT
        customer_id,
        SUM(transaction_type = 'purchase') purchase_count,
        DATEDIFF(MAX(transaction_date), MIN(transaction_date)) active_time,
        SUM(transaction_type = 'refund')/COUNT(*) refund_rate
    FROM customer_transactions
    GROUP BY customer_id
)
SELECT customer_id
FROM preprocess
WHERE
    purchase_count >= 3
    AND active_time >=30
    AND refund_rate <0.2
