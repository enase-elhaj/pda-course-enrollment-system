use pda_course_enrollment;
SHOW VARIABLES LIKE 'local_infile';
LOAD DATA LOCAL INFILE "C:/Users/enasa/OneDrive/Documents/students.csv"
INTO TABLE students
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\r\n'
(student_id, first_name, last_name, email, major, date_of_birth);
LOAD DATA LOCAL INFILE "C:/Users/enasa/OneDrive/Documents/departments.csv"
INTO TABLE departments
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\r\n'
(department_id, name, o􀆯ice_location);
LOAD DATA LOCAL INFILE 'C:/Users/enasa/OneDrive/Documents/instructors.csv'
INTO TABLE Instructors
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\r\n'
(instructor_id, first_name, last_name, email, department_id);
LOAD DATA LOCAL INFILE 'C:/Users/enasa/OneDrive/Documents/courses.csv'
INTO TABLE Courses
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\r\n'
(course_id, title, credit, instructor_id, department_id);
LOAD DATA LOCAL INFILE 'C:/Users/enasa/OneDrive/Documents/enrollment_records.csv'
INTO TABLE Enrollment_Records
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\r\n'
(student_id, course_id, enrollment_date, semester, final_grade);