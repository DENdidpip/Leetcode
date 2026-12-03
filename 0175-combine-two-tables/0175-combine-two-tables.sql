# Write your MySQL query statement 
select p.firstName, p.lastName, l.city, l.state
from Person p
left join Address l on l.personId = p.personId;