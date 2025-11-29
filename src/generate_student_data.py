# Python code to generate data for student relation:

import csv
from faker import Faker
import random

fake = Faker()

# Number of students to generate
NUM_STUDENTS = 10001

# List of possible majors
majors = [
    "Computer Science", "Software Engineering", "Information Technology", "Data Science",
    "Mathematics", "Physics", "Chemistry", "Biology", "Psychology", "Economics",
    "Finance", "Accounting", "History", "Political Science", "Sociology",
    "English Literature", "Philosophy", "Mechanical Engineering", "Civil Engineering",
    "Electrical Engineering"
]

# File to save data
file_path = "students.csv"

with open(file_path, mode='w', newline='') as file:
    writer = csv.writer(file)

    # Write header
    writer.writerow(["student_id", "first_name", "last_name", "email", "major", "date_of_birth"])

    for student_id in range(1, NUM_STUDENTS + 1):
        first_name = fake.first_name()
        last_name = fake.last_name()
        email = f"{first_name.lower()}.{last_name.lower()}{student_id}@university.edu"
        major = random.choice(majors)
        date_of_birth = fake.date_of_birth(minimum_age=18, maximum_age=60).strftime("%Y-%m-%d")

        writer.writerow([student_id, first_name, last_name, email, major, date_of_birth])

print(f"{NUM_STUDENTS} student records have been generated in {file_path}")