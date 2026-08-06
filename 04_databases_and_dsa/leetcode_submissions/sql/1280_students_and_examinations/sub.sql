# Write your MySQL query statement below
select 
    s.student_id, 
    s.student_name, 
    su.subject_name, 
    count(e.subject_name) attended_exams
from students s
cross join subjects su on 0=0
left join examinations e on (s.student_id, su.subject_name) = (e.student_id, e.subject_name) 
group by s.student_id, su.subject_name
order by student_id, subject_name