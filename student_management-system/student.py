from database import connect_db
class StudentOperations:
    def grade(self, marks):
        if marks >= 90:
            return "A"
        elif marks >= 75:
            return "B"
        elif marks >= 60:
            return "C"
        elif marks >= 40:
            return "D"
        else:
            return "Fail"
    def display_students(self, students):
        if not students:
            print("No student records found.")
            return
        print("\n{:<12} {:<20} {:<10} {:<10}".format(
            "Roll No", "Name", "Marks", "Grade"
        ))
        print("-" * 55)
        for roll, name, marks in students:
            print("{:<12} {:<20} {:<10} {:<10}".format(
                roll, name, marks, self.grade(marks)
            ))
    def add_student(self, name, marks):
        with connect_db() as conn:
            cursor = conn.execute(
                "INSERT INTO students (name, marks) VALUES (?, ?)",
                (name, marks)
            )
            roll_number = cursor.lastrowid
        print("Student added successfully!")
        print("Roll Number:", roll_number)
    def view_students(self):
        with connect_db() as conn:
            students = conn.execute(
                "SELECT * FROM students ORDER BY id"
            ).fetchall()
        self.display_students(students)
    def search_student(self, roll_number):
        with connect_db() as conn:
            student = conn.execute(
                "SELECT * FROM students WHERE id = ?",
                (roll_number,)
            ).fetchone()
        if student:
            self.display_students([student])
        else:
            print("Student not found.")
    def search_by_name(self, name):
        with connect_db() as conn:
            students = conn.execute(
                "SELECT * FROM students WHERE name LIKE ? ORDER BY name",
                (f"%{name}%",)
            ).fetchall()
        self.display_students(students)
    def update_marks(self, roll_number, marks):
        with connect_db() as conn:
            cursor = conn.execute(
                "UPDATE students SET marks = ? WHERE id = ?",
                (marks, roll_number)
            )
            updated = cursor.rowcount
        if updated:
            print("Student marks updated successfully!")
        else:
            print("Student not found.")
    def delete_student(self, roll_number):
        with connect_db() as conn:
            cursor = conn.execute(
                "DELETE FROM students WHERE id = ?",
                (roll_number,)
            )
            deleted = cursor.rowcount
        if deleted:
            print("Student deleted successfully!")
        else:
            print("Student not found.")
    def student_count(self):
        with connect_db() as conn:
            count = conn.execute(
                "SELECT COUNT(*) FROM students"
            ).fetchone()[0]
        print("Total Students:", count)
    def find_topper(self):
        with connect_db() as conn:
            students = conn.execute("""
                SELECT * FROM students
                WHERE marks = (
                    SELECT MAX(marks) FROM students
                )
                ORDER BY name
            """).fetchall()
        if students:
            print("\nTopper(s):")
            self.display_students(students)
        else:
            print("No student records found.")
    def class_average(self):
        with connect_db() as conn:
            average = conn.execute(
                "SELECT AVG(marks) FROM students"
            ).fetchone()[0]
        if average is None:
            print("No student records found.")
        else:
            print("Class Average:", round(average, 2))
    def sort_by_marks(self):
        with connect_db() as conn:
            students = conn.execute(
                "SELECT * FROM students ORDER BY marks DESC, name"
            ).fetchall()
        self.display_students(students)
    def sort_by_name(self):
        with connect_db() as conn:
            students = conn.execute(
                "SELECT * FROM students ORDER BY name ASC"
            ).fetchall()
        self.display_students(students)
    def failed_students(self):
        with connect_db() as conn:
            students = conn.execute(
                "SELECT * FROM students WHERE marks < 40 ORDER BY marks"
            ).fetchall()
        print("\nFailed Students:")
        self.display_students(students)
    def grade_a_students(self):
        with connect_db() as conn:
            students = conn.execute(
                "SELECT * FROM students WHERE marks >= 90 ORDER BY marks DESC"
            ).fetchall()
        print("\nGrade A Students:")
        self.display_students(students)
