✨ Personal Database Application — Online Course Enrollment System

A full Python + MySQL project demonstrating data engineering, database design, and administrative system development.

📌 Overview

This project implements a complete Online Course Enrollment System, built as part of my MSc in Applied Artificial Intelligence & Data Science.

The system includes:

A MySQL relational database

Full Python data generators for all tables (50,000+ rows)

A Python-based Admin Tool for managing the system

SQL scripts for creating and loading the entire database

📌 This project demonstrates my ability to work with:

 Database schema design

 Relational modeling (PKs, FKs, composite keys)

 Data generation for large datasets

 Python database applications

 SQL joins, SQL queries for CRUD operations and aggregations

 Data validation and constraints

📌 Database Schema

The database models a university enrollment system with the following relations:

Students:
student_id (PK),
first_name,
last_name,
email,
major,
date_of_birth

Courses:
course_id (PK),
title,
credit,
instructor_id (FK),
department_id (FK)

Enrollment_Records:

Composite primary key
((PK) student_id,
(PK) course_id),
enrollment_date,
semester,
final_grade

Instructors:
instructor_id (PK),
first_name,
last_name,
email,
department_id (FK)

Departments:
department_id (PK),
name,
office_location


The schema is implemented in:
 sql/course_enrollment_tables.sql

 Dataset Generation (Python)

Python was used to generate realistic synthetic data for all tables:

Table	Rows Generated
Students	10,001
Departments	9
Instructors	2,000
Courses	1,000
Enrollment_Records	49,917

Data generation respects foreign key constraints in the correct order:

Students
Departments
Instructors
Courses
Enrollment_Records

📁 Data Generators

All Python scripts are located in:

src/


Including:

student_generated_data.py

departments_generated_data.py

instructors_generated_data.py

course_generated_data.py

course_enrollment_generated_data.py

Output CSV files are available in the data/ folder.

📌 SQL Scripts
1️⃣ Create the Database Structure
sql/course_enrollment_tables.sql


Defines:

All tables

Primary keys

Foreign keys

Composite keys

Indexes

Constraints

2️⃣ Load Generated Data
sql/load_generated_data_into_tables.sql


Loads all CSV-generated datasets into MySQL using:

LOAD DATA LOCAL INFILE ...

📌️ Admin Tool (Python)

The project includes a fully interactive Admin Management Tool:

 src/adminTool.py

The tool supports:

✔ Add new course
✔ Update course credit
✔ View all students enrolled in a course
✔ Assign or change course instructor
✔ Display enrollment statistics (GROUP BY)
✔ Delete a student (with cascading behavior)

This administrative interface uses:

mysql.connector

menu-driven logic

SQL queries for CRUD operations

📌️Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/enase-elhaj/pda-course-enrollment-system.git
cd pda-course-enrollment-system

2️⃣ Install Python packages
pip install -r requirements.txt

3️⃣ Create database in MySQL
CREATE DATABASE course_enrollment;
USE course_enrollment;
SOURCE sql/course_enrollment_tables.sql;

4️⃣ Load data
SOURCE sql/load_generated_data_into_tables.sql;

5️⃣ Run the Admin Tool
cd src
python adminTool.py

📌️kills Demonstrated

This project highlights:

Relational modeling (ERD, FK constraints, composite keys)

Large-scale data generation (50k rows)

SQL (DDL, DML, JOINs, GROUP BY, DELETE CASCADE patterns)

Python automation (Faker, csv, random)

Backend development (menu-driven Python application)

Data engineering workflow (ETL-style loading)

📌️Future Enhancements

Add a GUI (Tkinter or a web interface)

Add user authentication (admin roles)

Export statistics as reports

Build a REST API for the system

Dockerize MySQL + Python tools

👩‍💻 Author

Enas Elhaj
MSc — Applied Artificial Intelligence & Data Science
University of Denver

GitHub: https://github.com/enase-elhaj