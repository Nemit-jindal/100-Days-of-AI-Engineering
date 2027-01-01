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

-- Employee Business Reporting System
-- Your task is to create a business reporting query set using the two tables.

-- You need to generate five business reports.

-- Report 1: Employee Department Report

-- Display:
-- - Employee ID
-- - Employee name
-- - Department name
-- - Salary
-- - City
-- Use INNER JOIN.

Select e.emp_id,e.name,d.department,e.salary,e.city from employees as e inner join departments as d on e.dept_id=d.dept_id;

-- Report 2: Complete Employee Report

-- Display all employees, including employees who do not have departments.

-- Use LEFT JOIN and COALESCE.
Select e.emp_id,e.name,COALESCE(d.department,'No Department') as department,e.salary,e.city from employees as e left join departments as d on e.dept_id=d.dept_id;

-- Report 3: Salary Classification Report

-- Display:
-- - Employee name
-- - Salary
-- - Salary category
-- - City
-- Use CASE WHEN.

Select e.name,e.salary,
CASE
When e.salary>=50000 then "High"
When e.salary>=30000 then "Medium"
Else "Low"
End as Salary_category,e.city from employees as e;

-- Report 4: Department Performance Report

-- Display:
-- - Department name
-- - Number of employees
-- - Average salary
-- - Highest salary
-- Use JOIN and GROUP BY.

Select d.department,COUNT(e.emp_id) as Number_of_Employees,AVG(e.salary) as Average_Salary,MAX(e.salary) as Highest_Salary from departments as d left join employees as e on e.dept_id=d.dept_id group by d.department;

-- Report 5: High Salary Report

-- Display employees earning more than the company's average salary.

Select e.name,e.salary,d.department from employees as e inner join departments as d on e.dept_id=d.dept_id where e.salary>(select AVG(salary) from employees);