import sqlite3
from authentication import Authentication
from student import StudentOperations
from validation import (
    get_student_name,
    get_marks,
    get_roll_number
)
from reports import generate_report
def main():
    authentication = Authentication()
    if not authentication.login():
        return
    operations = StudentOperations()
    while True:
        print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student by Roll Number")
        print("4. Update Student Marks")
        print("5. Delete Student")
        print("6. Search Student by Name")
        print("7. Student Count")
        print("8. Find Topper")
        print("9. Class Average")
        print("10. Sort by Marks")
        print("11. Sort by Name")
        print("12. Failed Students")
        print("13. Grade A Students")
        print("14. Generate Student Report")
        print("15. Exit")
        try:
            choice = int(input("\nEnter your choice: "))
            if choice == 1:
                name = get_student_name()
                marks = get_marks()
                operations.add_student(name, marks)
            elif choice == 2:
                operations.view_students()
            elif choice == 3:
                roll = get_roll_number()
                operations.search_student(roll)
            elif choice == 4:
                roll = get_roll_number()
                marks = get_marks()
                operations.update_marks(roll, marks)
            elif choice == 5:
                roll = get_roll_number()
                operations.delete_student(roll)
            elif choice == 6:
                name = get_student_name()
                operations.search_by_name(name)
            elif choice == 7:
                operations.student_count()
            elif choice == 8:
                operations.find_topper()
            elif choice == 9:
                operations.class_average()
            elif choice == 10:
                operations.sort_by_marks()
            elif choice == 11:
                operations.sort_by_name()
            elif choice == 12:
                operations.failed_students()
            elif choice == 13:
                operations.grade_a_students()
            elif choice == 14:
                generate_report()
            elif choice == 15:
                print("Thank you for using Student Management System!")
                break
            else:
                print("Invalid choice. Please select between 1 and 15.")
        except ValueError:
            print("Invalid input. Please enter a number.")
        except sqlite3.Error as error:
            print("Database Error:", error)
if __name__ == "__main__":
    main()
