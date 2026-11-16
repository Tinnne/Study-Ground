# Write your MySQL query statement below
select stock_name, sum(case operation when "Buy" then price*-1 else price end) capital_gain_loss
from stocks
group by stock_name
