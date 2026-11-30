# Employee Data Analysis

## Project Overview
This project focuses on analysing employee data using Python and Pandas.

The dataset contains 20 employee records with details such as employee ID, name, department, age, salary, experience, and city.

## Dataset Information
- Total Employees: 20
- Total Columns: 7
- File Name: employees.csv
- Dataset Type: Self-created sample dataset

## Data Analysis Performed
The following Pandas operations were performed:

1. Loaded the CSV dataset using `pd.read_csv()`.
2. Checked dataset shape using `df.shape`.
3. Checked dataset information using `df.info()`.
4. Generated descriptive statistics using `df.describe()`.
5. Checked missing values using `df.isna().sum()`.
6. Checked duplicate records using `df.duplicated().sum()`.

## Business Questions
1. Which department has the highest number of employees?
2. Which city has the highest average employee salary?
3. Which department pays the highest average salary?
4. What is the average work experience of employees?
5. Which age group has the highest number of employees?

## Tools and Technologies
- Python
- Pandas
- Jupyter Notebook
- Visual Studio Code
- Git and GitHub