#Python code to generate data for courses relation:

import csv
from faker import Faker
import random

fake = Faker()

# Number of courses to generate
NUM_COURSES = 1000 # thousands of rows as required

# Departments list (assuming IDs 1 to 9)
department_ids = list(range(1, 10))

# Instructors per department (assuming instructor IDs 1-2000)
# We'll assign instructors to departments randomly
instructors_by_department = {dep_id: [] for dep_id in department_ids}

# Suppose you have 2000 instructors, assign each randomly to a department
NUM_INSTRUCTORS = 2000
for instructor_id in range(1, NUM_INSTRUCTORS + 1):
    dept_id = random.choice(department_ids)
    instructors_by_department[dept_id].append(instructor_id)
# File to save data
file_path = "courses.csv"
with open(file_path, mode='w', newline='') as file:
    writer = csv.writer(file)
    for course_id in range(1, NUM_COURSES + 1):
        department_id = random.choice(department_ids)
        instructor_id = random.choice(instructors_by_department[department_id])
        title = fake.catch_phrase() # Generate some course titles
        credit = random.randint(1, 5) # Typical credit hours
        writer.writerow([course_id, title, credit, instructor_id, department_id])
        
print(f"{NUM_COURSES} course records have been generated in {file_path}")