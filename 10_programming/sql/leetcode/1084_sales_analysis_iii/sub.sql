# Write your MySQL query statement below
select product_id, product_name
from (
    select s.product_id, p.product_name, min(sale_date) min_date, max(sale_date) max_date
    from sales s
    left join product p on p.product_id = s.product_id
    group by product_id
) a
where min_date between "2019-01-01" and "2019-03-31" and max_date between "2019-01-01" and "2019-03-31"
