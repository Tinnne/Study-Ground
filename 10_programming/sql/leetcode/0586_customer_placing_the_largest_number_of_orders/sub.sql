# Write your MySQL query statement below
SELECT customer_number
FROM orders
GROUP BY customer_number
ORDER BY COUNT(*) DESC
LIMIT 1;

-- select a.customer_number
-- from (
--     select customer_number, count(*) order_count
--     from orders
--     group by customer_number
-- ) a
-- order by a.order_ocunt desc
-- limit 1
