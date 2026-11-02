# Write your MySQL query statement below
with cte as(
    select p.product_id, p.price,  u.units
    from prices p
    left join unitssold u on u.purchase_date between p.start_date and p.end_date and p.product_id = u.product_id
)
select product_id, round(ifnull(sum(price*units)/sum(units), 0), 2) average_price
from cte
group by product_id
