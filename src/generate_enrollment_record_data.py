# Python code to generate data for enrollment_records relation:

import csv
from faker import Faker
import random
from datetime import date

fake = Faker()

# Number of students and courses
NUM_STUDENTS = 10001
NUM_COURSES = 1000

# Possible grades
grades = ["A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "F"]

# Enrollment per student
MIN_COURSES_PER_STUDENT = 3
MAX_COURSES_PER_STUDENT = 7

# File to save data
file_path = "enrollment_records.csv"

# Helper function to determine semester based on date
def get_semester_from_date(enroll_date):
    month = enroll_date.month
    year = enroll_date.year
    if 1 <= month <= 5:
        return f"Spring {year}"
    elif 6 <= month <= 8:
        return f"Summer {year}"
    else:
        return f"Fall {year}"

# Track unique (student_id, course_id) pairs
enrolled_pairs = set()

with open(file_path, mode='w', newline='') as file:
    writer = csv.writer(file)

    # Write header row
    writer.writerow(["student_id", "course_id", "enrollment_date", "semester", "final_grade"])

    for student_id in range(1, NUM_STUDENTS + 1):

        # Choose number of courses for this student
        num_courses = random.randint(MIN_COURSES_PER_STUDENT, MAX_COURSES_PER_STUDENT)

        # Random unique subset of courses
        courses = random.sample(range(1, NUM_COURSES + 1), num_courses)

        for course_id in courses:

            # Skip duplicates
            if (student_id, course_id) in enrolled_pairs:
                continue

            enrolled_pairs.add((student_id, course_id))

            # Generate enrollment date
            enroll_date_obj = fake.date_between(start_date=date(2020, 1, 1), end_date=date.today())
            enrollment_date = enroll_date_obj.strftime("%Y-%m-%d")

            # Determine semester
            semester = get_semester_from_date(enroll_date_obj)

            # Assign random grade
            final_grade = random.choice(grades)

            # Write row to CSV
            writer.writerow([student_id, course_id, enrollment_date, semester, final_grade])

print(f"Enrollment records generated in {file_path} ({len(enrolled_pairs)} rows)")
