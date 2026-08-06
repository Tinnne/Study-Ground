# Write your MySQL query statement below
select name as Customers
from customers c
left join (
    select customerId
    from orders
    group by customerid
) o on c.id = o.customerId
where o.customerid is null
