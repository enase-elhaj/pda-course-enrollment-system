

import mysql.connector

mydb = mysql.connector.connect(
user='********',    #insert your username here
passwd='*********',  #insert your password here
database='pda_course_enrollment',
host='127.0.0.1', # localhost
allow_local_infile=1
)

# Create a cursor object
#myc = mydb.cursor()

# -------------------- ADMIN TOOL FUNCTIONS --------------------
def add_course():
    myc = mydb.cursor()
    print("\n--- Add New Course ---")
    course_id = input("Enter course ID: ")
    title = input("Enter course title: ")
    credit = input("Enter course credit hours: ")
    instructor_id = input("Enter instructor ID: ")
    department_id = input("Enter department ID: ")
    sql = """INSERT INTO Courses (course_id, title, credit, instructor_id, department_id)
    VALUES (%s, %s, %s, %s, %s)"""
    values = (course_id, title, credit, instructor_id, department_id)
    myc.execute(sql, values)
    mydb.commit()
    print("✅✅Course added successfully!")
    
    myc.close()

# -------------------- ADDITIONAL ADMIN FUNCTIONS --------------------
    
def update_course_credit():
    myc = mydb.cursor()
    print("\n--- Update Course Credit Hours ---")
    course_id = input("Enter the Course ID to update: ")
    new_credit = input("Enter the new credit value: ")
    # SQL query to update course credit
    sql = "UPDATE Courses SET credit = %s WHERE course_id = %s"
    values = (new_credit, course_id)
    myc.execute(sql, values)
    mydb.commit()
    if myc.rowcount > 0:
        print(f"✅✅ Course {course_id} updated successfully!")
    else:
        print("❌ No course found with that ID. Nothing was updated.")

    myc.close()

# -------------------- ADDITIONAL ADMIN FUNCTIONS --------------------

def show_students_in_course():
    myc = mydb.cursor()
    print("\n--- Students Enrolled in a Course ---")
    course_id = input("Enter course ID: ")
    sql = """SELECT s.student_id, s.first_name, s.last_name, e.semester
    FROM Enrollment_Records e
    JOIN Students s ON e.student_id = s.student_id
    WHERE e.course_id = %s"""

    values = (course_id,)
    myc.execute(sql,values)
    result = myc.fetchall()
    if result:
        for row in result:
            print(f"ID: {row[0]} | Name: {row[1]} {row[2]} | Semester: {row[3]}")
    else:
        print("❌ No enrolled students found for this course.")

    myc.close()

# -------------------- ADDITIONAL ADMIN FUNCTIONS --------------------
def assign_instructor():
    myc = mydb.cursor()
    print("\n--- Assign/Change Instructor for a Course ---")
    course_id = input("Enter course ID: ")
    new_instructor = input("Enter new instructor ID: ")
    sql = "UPDATE Courses SET instructor_id = %s WHERE course_id = %s"
    values = (new_instructor, course_id)
    myc.execute(sql, values)
    mydb.commit()
    if myc.rowcount > 0:
        print("✅✅ Instructor updated successfully!")
    else:
        print("❌ No course found. Instructor was not updated.")
    
    myc.close()

# -------------------- ADDITIONAL ADMIN FUNCTIONS --------------------
def show_enrollment_stats():
    myc = mydb.cursor()
    print("\n--- Enrollment Statistics (Students per Course) ---")
    sql = """SELECT c.title, COUNT(e.student_id) AS total_students
    FROM Courses c
    LEFT JOIN Enrollment_Records e ON c.course_id = e.course_id
    GROUP BY c.course_id, c.title
    ORDER BY total_students DESC"""
    myc.execute(sql)
    result = myc.fetchall()
    for row in result:
        print(f"Course: {row[0]} | Enrolled Students: {row[1]}")
    
    myc.close()

# -------------------- ADDITIONAL ADMIN FUNCTIONS --------------------
def delete_student():
    myc = mydb.cursor()
    print("\n--- Delete Student ---")
    student_id = input("Enter student ID to delete: ")
    # First delete enrollments if no cascade is enabled
    sql1 = "DELETE FROM Enrollment_Records WHERE student_id = %s"
    sql2 = "DELETE FROM Students WHERE student_id = %s"
    myc.execute(sql1, (student_id,))
    myc.execute(sql2, (student_id,))
    mydb.commit()
    if myc.rowcount > 0:
        print(f"✅✅ Student {student_id} deleted successfully!")
    else:
        print("❌ No student found with that ID.")

    myc.close()


# -------------------- MENU --------------------

def main_menu():
    while True:
        print("\n===== COURSE ADMIN TOOL =====")
        print("1. Add new course")
        print("2. Update course credit")
        print("3. Show students enrolled in a course")
        print("4. Assign/change instructor for a course")
        print("5. Show enrollment statistics")
        print("6. Delete a student")
        print("7. Exit")
        choice = input("Enter number of the choice: ")
        if choice == "1":
            add_course()
        elif choice == "2":
            update_course_credit()
        elif choice == "3":
            show_students_in_course()
        elif choice == "4":
            assign_instructor()
        elif choice == "5":
            show_enrollment_stats()
        elif choice == "6":
            delete_student()
        elif choice == "7":
            print("Exiting program...")
            break     
        else:
            print("❌❌ Invalid choice, try again.")
        
# -------------------- RUN PROGRAM --------------------
main_menu()

mydb.close()