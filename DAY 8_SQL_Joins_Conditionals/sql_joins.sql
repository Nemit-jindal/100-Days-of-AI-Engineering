CREATE TABLE IF NOT EXISTS departments (
    dept_id INTEGER PRIMARY KEY,
    department TEXT
);

CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT,
    salary INTEGER,
    dept_id INTEGER,
    city TEXT
);

INSERT OR IGNORE INTO departments VALUES
(101, 'IT'),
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

-- Inner join 
SELECT
    e.name,
    d.department
FROM employees AS e
INNER JOIN departments AS d
ON e.dept_id = d.dept_id;

--Left Join

Select e.name, d.department
from employees as e Left join departments as d on e.dept_id = d.dept_id;

-- Right Join
-- Select e.name, d.department
-- from employees as e Right join departments as d on e.dept_id = d.dept_id;

-- SQL Aliases
Select e.name AS Employee_Name, d.department AS Department_Name
from employees as e Left join departments as d on e.dept_id = d.dept_id;

-- CASE Statement
Select name,salary,
CASE
When salary>=50000 then "High"
When salary>=30000 then "Medium"
Else "Low"
End as Salary_category
from employees;

-- NULL Handling

Select name, coalesce(department,'Not Assigned') as department from employees as e Left join departments as d on e.dept_id = d.dept_id;


--Subqurries

SELECT name,salary FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);