# Write your MySQL query statement below
select "Low Salary" category, sum(income<20000) accounts_count from accounts
union
select "Average Salary" category, sum(income>=20000 and income <=50000) accounts_count from accounts
union
select "High Salary" category, sum(income>50000) accounts_count from accounts
