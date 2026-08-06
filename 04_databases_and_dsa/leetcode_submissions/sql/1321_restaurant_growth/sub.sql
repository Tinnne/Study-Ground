# Write your MySQL query statement below
with cte as (
    select visited_on, sum(amount) sum_amt
    from customer
    group by visited_on
)
select visited_on, amount, round(amount/7, 2) average_amount
from (
    select 
        visited_on, 
        row_number() over(order by visited_on) rn,
        sum(sum_amt) over (order by visited_on rows between 6 preceding and current row) amount
    from cte
) a
where rn >=7