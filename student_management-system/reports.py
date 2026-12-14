from pathlib import Path
from database import connect_db
from student import StudentOperations
def generate_report():
    with connect_db() as conn:
        students = conn.execute(
            "SELECT * FROM students ORDER BY id"
        ).fetchall()
    if not students:
        print("No student records available.")
        return
    operations = StudentOperations()
    report_path = Path(__file__).resolve().parent / "student_report.txt"
    with open(report_path, "w", encoding="utf-8") as file:
        file.write("STUDENT PERFORMANCE REPORT\n")
        file.write("=" * 55 + "\n\n")
        for roll, name, marks in students:
            grade = operations.grade(marks)
            file.write(
                f"Roll Number: {roll}\n"
                f"Student Name: {name}\n"
                f"Marks: {marks}\n"
                f"Grade: {grade}\n"
                + "-" * 35 + "\n"
            )
        file.write(f"\nTotal Students: {len(students)}\n")
        average = sum(student[2] for student in students) / len(students)
        file.write(f"Class Average: {average:.2f}\n")
    print("Report generated successfully!")
    print("Saved at:", report_path)
