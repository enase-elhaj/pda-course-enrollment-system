#Python code to generate data for departments relation:

import csv
from faker import Faker

fake = Faker()

# Departments list
departments = [
"Computer Science & IT",
"Mathematics",
"Physics",
"Chemistry",
"Biology",
"Social Sciences",
"Economics & Business",
"Humanities",
"Engineering"
]

# File to save data
file_path = "departments.csv"
with open(file_path, mode='w', newline='') as file:
    writer = csv.writer(file)
    for department_id, name in enumerate(departments, start=1):
        office_location = fake.building_number() + " " + fake.street_name() # fake office location
        writer.writerow([department_id, name, office_location])
        
print(f"{len(departments)} department records have been generated in {file_path}")