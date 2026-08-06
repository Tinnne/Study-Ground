# Write your MySQL query statement below
select 
    product_id, 
    year first_year,
    quantity,
    price
from (
    select *,
        rank() over(partition by product_id order by year) rnk
    from sales
) a
where rnk = 1