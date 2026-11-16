# Write your MySQL query statement below
select product_id, "store1" store, store1 price from products where store1
union all
select product_id, "store2" store, store2 price from products where store2
union all
select product_id, "store3" store, store3 price from products where store3
