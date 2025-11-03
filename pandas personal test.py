"""
Data Engineering Practice Setup
Run this script to create a database and CSV files for practice
"""

import sqlite3
import pandas as pd
import random
from datetime import datetime, timedelta


# ============================================
# PART 1: CREATE DATABASE WITH SAMPLE DATA
# ============================================

def create_database():
    """Create SQLite database with multiple tables"""

    conn = sqlite3.connect('company.db')
    cursor = conn.cursor()

    # Create employees table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS employees (
        employee_id INTEGER PRIMARY KEY,
        first_name TEXT,
        last_name TEXT,
        email TEXT,
        department TEXT,
        salary REAL,
        hire_date TEXT,
        is_active INTEGER
    )
    ''')

    # Create sales table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        sale_id INTEGER PRIMARY KEY,
        employee_id INTEGER,
        product_name TEXT,
        sale_amount REAL,
        sale_date TEXT,
        region TEXT
    )
    ''')

    # Generate sample employee data
    departments = ['Engineering', 'Sales', 'Marketing', 'HR', 'Finance']
    first_names = ['John', 'Jane', 'Bob', 'Alice', 'Charlie', 'Diana', 'Eve', 'Frank', 'Grace', 'Henry']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez',
                  'Martinez']

    employees_data = []
    for i in range(1, 51):
        first = random.choice(first_names)
        last = random.choice(last_names)
        email = f"{first.lower()}.{last.lower()}@company.com"
        dept = random.choice(departments)
        salary = random.randint(40000, 120000)
        hire_date = (datetime.now() - timedelta(days=random.randint(30, 1825))).strftime('%Y-%m-%d')
        is_active = random.choice([1, 1, 1, 0])  # 75% active

        employees_data.append((i, first, last, email, dept, salary, hire_date, is_active))

    cursor.executemany('''
    INSERT INTO employees VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', employees_data)

    # Generate sample sales data
    products = ['Laptop', 'Monitor', 'Keyboard', 'Mouse', 'Headphones', 'Webcam', 'Desk', 'Chair']
    regions = ['North', 'South', 'East', 'West']

    sales_data = []
    for i in range(1, 201):
        emp_id = random.randint(1, 50)
        product = random.choice(products)
        amount = random.randint(100, 5000)
        sale_date = (datetime.now() - timedelta(days=random.randint(1, 365))).strftime('%Y-%m-%d')
        region = random.choice(regions)

        sales_data.append((i, emp_id, product, amount, sale_date, region))

    cursor.executemany('''
    INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?)
    ''', sales_data)

    conn.commit()
    conn.close()

    print("✅ Database 'company.db' created successfully!")
    print(f"   - {len(employees_data)} employees")
    print(f"   - {len(sales_data)} sales records")


def create_messy_csv():
    """Create a messy CSV file for cleaning practice"""

    messy_data = {
        'employee_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        'name': ['  John Doe  ', 'Jane Smith', '  Bob Johnson', 'Alice Brown  ', 'Charlie Wilson',
                 '', 'Diana Prince', 'Eve Adams', '  Frank Miller  ', 'Grace Lee'],
        'age': [25, None, 35, 28, 42, 30, None, 45, 33, 29],
        'salary': ['50000', '60000', 'N/A', '55000', '75000', '65000', '70000', 'MISSING', '58000', '62000'],
        'department': ['Engineering', 'Marketing', 'Engineering', 'Sales', None,
                       'Engineering', 'HR', 'Finance', 'Sales', 'Marketing'],
        'hire_date': ['2023-01-15', '2023-03-20', '2022-11-10', '2023-06-01', '2021-08-15',
                      '2023-02-14', '2022-09-30', '2021-12-05', '2023-04-18', '2022-07-22']
    }

    df = pd.DataFrame(messy_data)
    df.to_csv('employees_messy.csv', index=False)

    print("✅ CSV file 'employees_messy.csv' created successfully!")


# ============================================
# PART 2: PRACTICE EXERCISES
# ============================================

def practice_exercise_1():
    """
    EXERCISE 1: Read from Database
    - Connect to the SQLite database
    - Read the employees table into a pandas DataFrame
    - Display first 10 rows
    - Show column info and basic statistics
    """

    print("\n" + "=" * 50)
    print("EXERCISE 1: Read from Database")
    print("=" * 50)

    # YOUR CODE HERE:
    # conn = sqlite3.connect('company.db')
    # df = pd.read_sql_query("SELECT * FROM employees", conn)
    # print(df.head(10))
    # print(df.info())
    # print(df.describe())
    # conn.close()
    """
    Connect to the SQLite database
    - Connect to the SQLite database
    -print head the 5 parts
    -print the info
    """
    conn = sqlite3.connect('company.db')
    df = pd.read_sql_query("SELECT * FROM employees", conn)
    print(df.head(5).to_string())
    print('df.info ' + '-' *30)
    print(df.info())

    pass


def practice_exercise_2():
    """
    EXERCISE 2: Clean Messy Data
    - Read employees_messy.csv
    - Remove leading/trailing whitespace from 'name'
    - Fill missing ages with median age
    - Replace 'N/A' and 'MISSING' in salary with 0, then convert to numeric
    - Fill missing departments with 'Unassigned'
    - Save cleaned data to 'employees_clean.csv'
    """

    print("\n" + "=" * 50)
    print("EXERCISE 2: Clean Messy Data")
    print("=" * 50)

    # YOUR CODE HERE:
    # df = pd.read_csv('employees_messy.csv')
    # df['name'] = df['name'].str.strip()
    # df['age'].fillna(df['age'].median(), inplace=True)
    # df['salary'] = df['salary'].replace(['N/A', 'MISSING'], '0')
    # df['salary'] = pd.to_numeric(df['salary'])
    # df['department'].fillna('Unassigned', inplace=True)
    # df.to_csv('employees_clean.csv', index=False)
    # print(df)

    pass


def practice_exercise_3():
    """
    EXERCISE 3: Transform and Aggregate
    - Read employees from database
    - Filter only active employees (is_active = 1)
    - Group by department
    - Calculate average salary and count of employees per department
    - Sort by average salary descending
    """

    print("\n" + "=" * 50)
    print("EXERCISE 3: Transform and Aggregate")
    print("=" * 50)

    # YOUR CODE HERE:
    # conn = sqlite3.connect('company.db')
    # df = pd.read_sql_query("SELECT * FROM employees WHERE is_active = 1", conn)
    # grouped = df.groupby('department').agg({
    #     'salary': 'mean',
    #     'employee_id': 'count'
    # }).rename(columns={'employee_id': 'employee_count', 'salary': 'avg_salary'})
    # grouped = grouped.sort_values('avg_salary', ascending=False)
    # print(grouped)
    # conn.close()

    pass


def practice_exercise_4():
    """
    EXERCISE 4: Join Tables
    - Read both employees and sales tables
    - Join them on employee_id
    - Calculate total sales per employee
    - Show top 10 salespeople with their names and total sales
    """

    print("\n" + "=" * 50)
    print("EXERCISE 4: Join Tables")
    print("=" * 50)

    # YOUR CODE HERE:
    # conn = sqlite3.connect('company.db')
    # employees = pd.read_sql_query("SELECT * FROM employees", conn)
    # sales = pd.read_sql_query("SELECT * FROM sales", conn)
    # merged = sales.merge(employees, on='employee_id')
    # top_sales = merged.groupby(['employee_id', 'first_name', 'last_name'])['sale_amount'].sum()
    # top_sales = top_sales.sort_values(ascending=False).head(10)
    # print(top_sales)
    # conn.close()

    pass


def practice_exercise_5():
    """
    EXERCISE 5: Create New Table
    - Calculate monthly sales totals by region
    - Create a new table called 'monthly_sales_summary'
    - Write this aggregated data to the database
    """

    print("\n" + "=" * 50)
    print("EXERCISE 5: Create New Table")
    print("=" * 50)

    # YOUR CODE HERE:
    # conn = sqlite3.connect('company.db')
    # sales = pd.read_sql_query("SELECT * FROM sales", conn)
    # sales['sale_date'] = pd.to_datetime(sales['sale_date'])
    # sales['month'] = sales['sale_date'].dt.to_period('M').astype(str)
    # monthly = sales.groupby(['month', 'region'])['sale_amount'].sum().reset_index()
    # monthly.to_sql('monthly_sales_summary', conn, if_exists='replace', index=False)
    # print(monthly)
    # conn.close()

    pass


# ============================================
# PART 3: SOLUTION CHECKER
# ============================================

def check_solutions():
    """Verify your solutions"""

    print("\n" + "=" * 50)
    print("CHECKING YOUR SOLUTIONS")
    print("=" * 50)

    try:
        # Check if cleaned CSV exists
        df = pd.read_csv('employees_clean.csv')
        print("✅ Exercise 2: employees_clean.csv found!")
    except:
        print("❌ Exercise 2: employees_clean.csv not found")

    try:
        # Check if new table exists
        conn = sqlite3.connect('company.db')
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='monthly_sales_summary'")
        if cursor.fetchone():
            print("✅ Exercise 5: monthly_sales_summary table found!")
        else:
            print("❌ Exercise 5: monthly_sales_summary table not found")
        conn.close()
    except:
        print("❌ Error checking database")


# ============================================
# MAIN EXECUTION
# ============================================

if __name__ == "__main__":
    print("\n🚀 DATA ENGINEERING PRACTICE SETUP\n")

    # Create the database and CSV files
    # create_database()
    # create_messy_csv()

    print("\n" + "=" * 50)
    print("SETUP COMPLETE! Ready to practice.")
    print("=" * 50)
    print("\nFiles created:")
    print("  📁 company.db - SQLite database with employees and sales tables")
    print("  📄 employees_messy.csv - Messy CSV for cleaning practice")

    print("\n📚 PRACTICE EXERCISES:")
    print("  1. Read from Database")
    print("  2. Clean Messy Data")
    print("  3. Transform and Aggregate")
    print("  4. Join Tables")
    print("  5. Create New Table")

    print("\n🎯 TO PRACTICE:")
    print("  1. Uncomment the code in each practice_exercise_X() function")
    print("  2. Run each function to complete the exercise")
    print("  3. Run check_solutions() to verify your work")

    print("\n💡 QUICK START:")
    print("  practice_exercise_1()  # Start here!")
    practice_exercise_1()
    print("  practice_exercise_2()  # Then this")
    print("  # ... and so on")
    print("  check_solutions()      # Check your work")