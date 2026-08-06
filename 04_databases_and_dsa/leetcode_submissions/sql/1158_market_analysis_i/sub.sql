# Write your MySQL query statement below
select u.user_id buyer_id, u.join_date, ifnull(a.orders_in_2019,0) orders_in_2019
from (
    select buyer_id, count(*) orders_in_2019
    from orders
    where year(order_date) = 2019
    group by buyer_id
) a
right join users u on u.user_id = a.buyer_id
