CREATE TABLE IF NOT EXISTS employees (
    emp_id INT PRIMARY KEY,
    name VARCHAR(50),
    salary INT,
    dept_id INT,
    city VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS departments (
    dept_id INT PRIMARY KEY,
    department VARCHAR(50)
);

INSERT OR IGNORE INTO departments VALUES(101, 'IT'),
(102, 'HR'),
(103, 'Finance'),
(104, 'Marketing'),
(105, 'Operations');

INSERT OR IGNORE INTO employees VALUES
(1, 'Rahul', 55000, 101, 'Bangalore'),
(2, 'Aman', 35000, 102, 'Delhi'),
(3, 'Priya', 65000, 101, 'Mumbai'),
(4, 'Neha', 45000, 103, 'Bangalore'),
(5, 'Karan', 25000, NULL, 'Chandigarh'),
(6, 'Simran', 70000, 104, 'Delhi'),
(7, 'Arjun', 30000, 102, 'Mumbai'),
(8, 'Riya', 80000, 103, 'Bangalore'),
(9, 'Mohit', 40000, 101, 'Delhi'),
(10, 'Anjali', 50000, NULL, 'Chandigarh');

-- INNER JOIN exercises
-- Write queries for:
-- 1. Display employee names and their department names.
-- 2. Display employees working in the IT department.
-- 3. Display employees working in Finance.
-- 4. Display employee names, salaries and department names.
-- 5. Display employees whose salary is greater than ₹40,000 along with their department names.

--Inner Join

Select e.name,d.department from employees as e Inner join departments as d on e.dept_id=d.dept_id;

Select e.name,d.department from employees as e Inner join departments as d on e.dept_id=d.dept_id where d.department='IT';

Select e.name,d.department from employees as e Inner join departments as d on e.dept_id=d.dept_id where d.department='Finance';

Select e.name,e.salary,d.department from employees as e Inner join departments as d on e.dept_id=d.dept_id;

Select e.name,d.department from employees as e inner join departments as d on e.dept_id=d.dept_id where e.salary>40000;

-- LEFT JOIN exercises 
-- 6. Display all employees, including those without a department.
-- 7. Display all departments, including departments with no employees.
-- 8. Find employees who do not belong to any department.
-- 9. Find departments that currently have no employees.

Select * from employees as e left join departments as d on e.dept_id=d.dept_id;

Select * from departments as d left join employees as e on e.dept_id=d.dept_id;

Select * from employees as e left join departments as d on e.dept_id=d.dept_id where d.department is null;

Select * from departments as d left join employees as e on e.dept_id=d.dept_id where e.name is null;

-- CASE WHEN exercises 

-- 10. Display employee names and salary categories:
-- - Salary greater than or equal to 60,000: High
-- - Salary greater than or equal to 40,000: Medium
-- - Otherwise: Low
-- 11. Create a new column called experience_level using salary:
-- - Salary greater than or equal to 60,000: Senior
-- - Salary greater than or equal to 40,000: Mid-Level
-- - Otherwise: Junior
-- 12. Display employee names and classify their city:
-- - Bangalore: South
-- - Delhi: North
-- - Mumbai: West
-- - Chandigarh: North
-- - Otherwise: Other

Select name,salary,
CASE
when salary>=60000 then "High"
when salary>=40000 then "Medium"
else "Low"
End as Salary_category from employees;

Select name,salary,
CASE
when salary>=60000 then "Senior"
when salary>=40000 then "Mid-level"
else "Junior"
End as Experience_level from employees;

Select name,city,
CASE
when city='Bangalore' then "South"
when city='Delhi' then "North"
when city='Mumbai' then "West"
when city='Chandigarh' then "North"
else "Other"
End as City_Region from employees;

-- NULL handling exercises 
-- 13. Display employees whose department ID is NULL.
-- 14. Display all employees and replace missing department IDs with 0 using COALESCE.
-- 15. Display all employees and replace missing department names with 'Not Assigned'.

Select * from employees where dept_id is null;

Select name,coalesce(dept_id,0) as dept_id from employees;

Select e.name, coalesce(d.department,'Not Assigned') as department from employees as e left join departments as d on e.dept_id=d.dept_id;

-- Subquery exercises 
-- 16. Find employees earning more than the average salary.
-- 17. Find employees earning the highest salary.
-- 18. Find employees earning less than the average salary.
-- 19. Find employees working in the same department as Rahul.
-- 20. Find departments having at least two employees using a subquery.

Select name,salary from employees where salary>(Select AVG(salary) from employees);

Select name,salary from employees where salary=(Select MAX(salary) from employees);

Select name,salary from employees where salary<(Select AVG(salary) from employees);

Select name,dept_id from employees where dept_id=(Select dept_id from employees where name='Rahul');

Select department from departments where dept_id in (Select dept_id from employees group by dept_id having count(emp_id)>=2);