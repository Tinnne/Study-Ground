# Write your MySQL query statement below

select product_id, new_price price
from products
where (product_id, change_date) in (
    select product_id, max(change_date)
    from products
    where change_date <= "2019-08-16"
    group by product_id
)
union all
select product_id, 10 price
from products
group by product_id
having min(change_date) > "2019-08-16"

-- select product_id, max(price) price
-- from (
--     select p.product_id, case when p.change_date = a.last_date then p.new_price when isnull(a.last_date) then 10 end price
--     from products p
--     left join (
--         select product_id, max(change_date) last_date
--         from products
--         where change_date <= "2019-08-16"
--         group by product_id
--     ) a on p.product_id = a.product_id
-- ) b
-- where not isnull(price)
-- group by product_id
