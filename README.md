# E-Commerce Order Analytics System

## Project Overview

This project was developed as part of the **Celebal Technologies Data Engineering Internship (Week 8 Mini Project)**.

The objective of this project is to simulate an e-commerce analytics system by generating realistic order data, cleaning inconsistent records, loading the cleaned data into a SQLite database, performing SQL analysis, and generating business reports through Python.

---

## Objectives

* Generate realistic e-commerce datasets.
* Introduce common real-world data quality issues.
* Clean and validate the generated data using Python.
* Store cleaned data in a SQLite database.
* Perform business analysis using SQL.
* Build a command-line reporting tool.
* Handle common edge cases through Python test cases.

---

## Technologies Used

* Python 3
* SQLite
* Pandas
* Faker
* SQL
* VS Code
* Git & GitHub

---

## Project Structure

```text
Ecommerce-order-analytics/
│
├── raw_data/
│   ├── customers.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── products.csv
│
├── cleaned_data/
│   ├── orders_cleaned.csv
│   └── products_cleaned.csv
│
├── reports/
│   └── cleaning_report.txt
│
├── ecommerce.db
│
├── data_generator.py
├── data_cleaning.py
├── load_to_sqlite.py
├── run_reports.py
├── test_cases.py
├── sql_queries.sql
│
└── README.md
```

---

# Phase 1 – Data Generation

Four CSV datasets were generated with more than **500 records** each.

### Files Generated

* customers.csv
* products.csv
* orders.csv
* order_items.csv

### Intentional Data Issues

The generated datasets include the following intentional data quality issues:

* 5% of orders contain NULL customer IDs.
* 3% of order items contain negative quantities.
* Some order dates use an incorrect date format (DD-MM-YYYY).
* Some product names contain extra spaces and inconsistent letter casing.
* 2% of customer email addresses are intentionally invalid.

---

# Phase 2 – Data Cleaning

Python scripts were developed to clean and validate the datasets.

### Implemented Functions

### clean_orders()

* Standardizes order date formats.
* Handles missing customer IDs.

### clean_products()

* Removes unnecessary spaces.
* Converts product names to Title Case.

### validate_emails()

* Detects invalid customer email addresses.

### check_referential_integrity()

* Finds order items that reference non-existing orders.

### Output

* Cleaned CSV files
* Cleaning report summarizing all detected issues

---

# Phase 3 – SQL Analysis

The cleaned datasets were loaded into a SQLite database.

A total of **16 SQL queries** were implemented.

## Basic Queries

* Total revenue by product category
* Top 10 customers by total revenue
* Month-wise order count

## Intermediate Queries

* Customers with no delivered items
* Products with more returns than purchases
* Return rate by category

## Advanced Queries

* Running Total
* DENSE_RANK()
* LAG() and LEAD()
* Multi-Level CTE
* NTILE()
* Year-over-Year Comparison
* FIRST_VALUE()
* LAST_VALUE()
* CUME_DIST()
* Cohort Analysis
* Self Join with Window Functions

---

# Phase 4 – Python + SQLite Integration

A command-line reporting tool was developed.

### Features

* Accepts report type (Daily / Weekly / Monthly)
* Accepts user-defined date range
* Connects to SQLite database
* Displays:

  * Total Orders
  * Total Revenue
  * Unique Customers
  * Top 3 Products
  * Revenue comparison with the previous period

---

# Phase 5 – Edge Case Handling

Python test functions were created to validate common data issues.

### Test Cases

* Invalid Order ID
* Discount greater than 100%
* Zero Quantity
* Future Order Date

---

# Business Metrics Calculated

* Revenue by Category
* Customer Revenue
* Monthly Sales
* Return Rate
* Product Rankings
* Running Revenue
* Customer Segmentation
* Cohort Analysis
* Year-over-Year Growth

---

# How to Run the Project

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Generate Data

```bash
python data_generator.py
```

## Clean Data

```bash
python data_cleaning.py
```

## Load Data into SQLite

```bash
python load_to_sqlite.py
```

## Run SQL Queries

Open `sql_queries.sql` using the SQLite extension in VS Code and execute the queries.

## Generate Reports

```bash
python run_reports.py
```

## Execute Test Cases

```bash
python test_cases.py
```

---

# Learning Outcomes

Through this project, I gained practical experience in:

* Python programming
* Data generation
* Data cleaning
* Data validation
* SQLite database management
* SQL querying
* Window functions
* Common Table Expressions (CTEs)
* Business reporting
* Git and GitHub project management

---

# Author

**Md Sahil Ansari**

**Data Engineering Intern**

Celebal Technologies Internship

---


