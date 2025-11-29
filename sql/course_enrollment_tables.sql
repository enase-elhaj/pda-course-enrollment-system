use pda_course_enrollment;
-- 1. Students table
CREATE TABLE Students (
student_id INT AUTO_INCREMENT,
first_name VARCHAR(50) NOT NULL,
last_name VARCHAR(50) NOT NULL,
email VARCHAR(100) UNIQUE NOT NULL,
major VARCHAR(50),
date_of_birth DATE,
PRIMARY KEY (student_id)
);
-- 2. Departments table
CREATE TABLE Departments (
department_id INT AUTO_INCREMENT,
name VARCHAR(100) NOT NULL,
o􀆯ice_location VARCHAR(100),
PRIMARY KEY (department_id)
);
-- 3. Instructors table
CREATE TABLE Instructors (
instructor_id INT AUTO_INCREMENT,
first_name VARCHAR(50) NOT NULL,
last_name VARCHAR(50) NOT NULL,
email VARCHAR(100) UNIQUE NOT NULL,
department_id INT,
PRIMARY KEY (instructor_id),
FOREIGN KEY (department_id) REFERENCES Departments(department_id)
);
-- 4. Courses table
CREATE TABLE Courses (
course_id INT AUTO_INCREMENT,
title VARCHAR(100) NOT NULL,
credit INT NOT NULL,
instructor_id INT,
department_id INT,
PRIMARY KEY (course_id),
FOREIGN KEY (instructor_id) REFERENCES Instructors(instructor_id),
FOREIGN KEY (department_id) REFERENCES Departments(department_id)
);
-- 5. Enrollment_Records table
CREATE TABLE Enrollment_Records (
student_id INT,
course_id INT,
enrollment_date DATE,
semester VARCHAR(20),
final_grade CHAR(2),
PRIMARY KEY (student_id, course_id),
FOREIGN KEY (student_id) REFERENCES Students(student_id),
FOREIGN KEY (course_id) REFERENCES Courses(course_id)
);