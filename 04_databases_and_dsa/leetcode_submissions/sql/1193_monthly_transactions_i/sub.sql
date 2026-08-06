# Write your MySQL query statement below
select date_format(trans_date, "%Y-%m") month, country, 
    count(trans_date) trans_count, 
    count(case state when "approved" then 1 end) approved_count, 
    sum(amount) trans_total_amount, 
    sum(case state when "approved" then amount else 0 end) approved_total_amount
from transactions
group by month, country