#Python code to generate data for instructors relation:

import csv
from faker import Faker
import random

fake = Faker()

# Number of instructors to generate
NUM_INSTRUCTORS = 2000 # thousands of rows as required

# Assuming you already have these department IDs from your Departments table
department_ids = list(range(1, 10)) # If you have 9 departments

# File to save data
file_path = "instructors.csv"

with open(file_path, mode='w', newline='') as file:
    writer = csv.writer(file)
    for instructor_id in range(1, NUM_INSTRUCTORS + 1):
        first_name = fake.first_name()
        last_name = fake.last_name()
        email = f"{first_name.lower()}.{last_name.lower()}{instructor_id}@university.edu"
        department_id = random.choice(department_ids)
        writer.writerow([instructor_id, first_name, last_name, email, department_id])
        
print(f"{NUM_INSTRUCTORS} instructor records have been generated in {file_path}")