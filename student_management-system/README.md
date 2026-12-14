# Student Management System

**A Python-Based Student Record Management and Performance Analysis Application**

## 1. Project Description

The Student Management System is a menu-driven Python application developed to manage student records and analyze academic performance.

It uses Python, SQLite, SQL, and Object-Oriented Programming (OOP) to perform student record operations, calculate grades, identify toppers, and generate performance reports.

## 2. Technologies Used

- Python
- SQLite
- SQL
- Object-Oriented Programming (OOP)
- Modular Programming

## 3. Admin Login Details

The application requires administrator login before accessing the main menu.

**Demo Login Credentials**

| Login Field | Value |
|---|---|
| Username | `admin` |
| Password | `1234` |

**How to log in:**

1. Execute the application using `python main.py`.
2. Enter the username `admin`.
3. Enter the password `1234`.
4. After successful authentication, you can access all 15 application features.

**Note:** These are hardcoded demonstration credentials intended for testing and educational purposes only. They are not suitable for production environments.

## 4. Application Features

The application includes 15 operations:

| No. | Feature | Functionality |
|---:|---|---|
| 1 | Add Student | Register a new student |
| 2 | View Students | Display all student records |
| 3 | Search Student by Roll Number | Find a student using roll number |
| 4 | Update Student Marks | Modify student marks |
| 5 | Delete Student | Remove student information |
| 6 | Search Student by Name | Search using student name |
| 7 | Student Count | Calculate total student records |
| 8 | Find Topper | Identify highest-scoring student(s) |
| 9 | Class Average | Calculate average marks |
| 10 | Sort by Marks | Arrange students by marks |
| 11 | Sort by Name | Arrange students alphabetically |
| 12 | Failed Students | Display students scoring below 40 |
| 13 | Grade A Students | Display students scoring 90 or above |
| 14 | Generate Student Report | Create a performance report |
| 15 | Exit | Close the application |

## 5. Grading System

| Marks | Grade |
|---|---|
| 90–100 | A |
| 75–89 | B |
| 60–74 | C |
| 40–59 | D |
| Below 40 | Fail |

## 6. Project Folder Structure

```text
Student_Management_System/
│
├── main.py
├── authentication.py
├── database.py
├── validation.py
├── student.py
├── reports.py
├── README.md
└── .gitignore
```

### Python Module Details

| File | Responsibility |
|---|---|
| main.py | Application entry point and menu |
| authentication.py | Admin login |
| database.py | SQLite database connection and table creation |
| validation.py | Input validation |
| student.py | Student operations and performance analysis |
| reports.py | Student report generation |
| .gitignore | Excludes unnecessary files |

## 7. Database Management

**Database:** SQLite

**Table:** `students`

| Column | Description |
|---|---|
| id | Unique student roll number |
| name | Student name |
| marks | Student marks |

The database and student table are automatically created when the application runs.

Student records are stored persistently using SQLite.

#### 8. How to Run the Project

Follow these steps to execute the Student Management System on your computer.

### Step 1: Install Python

Make sure Python is installed on your computer.

Check the Python version using the VS Code terminal:

```bash
python --version
```

### Step 2: Open the Project in VS Code

1. Open Visual Studio Code.
2. Select **File → Open Folder**.
3. Choose the `Student_Management_System` project folder.
4. Open the integrated terminal using **Terminal → New Terminal**.

### Step 3: Run the Application

Enter the following command in the terminal:

```bash
python main.py
```

### Step 4: Admin Login

After running the program, the admin login screen will appear.

Enter the following credentials:

| Field | Value |
|---|---|
| Username | `admin` |
| Password | `1234` |

After successful login, the Student Management System main menu will be displayed.

### Step 5: Select a Menu Option

Choose any option from 1 to 15 to perform the required operation.

For example:

- Enter `1` to add a student.
- Enter `2` to view all students.
- Enter `3` to search by roll number.
- Enter `4` to update student marks.
- Enter `14` to generate a student performance report.
- Enter `15` to exit the application.

### Step 6: Database Creation

The SQLite database (`students.db`) and students table are automatically created when the application starts.

Student records are stored in the database and remain available when you run the application again.

### Step 7: Generate Student Report

Select option `14` from the main menu.

The application automatically creates a file named `student_report.txt` in the project folder.

**Note:** No external Python packages are required to run this project. It uses Python standard-library modules.

## 9. Student Performance Report

The application generates a text report when the user selects option 14.

The generated `student_report.txt` includes:

- Roll number
- Student name
- Marks
- Grade
- Total students
- Class average

The report is saved automatically in the project folder.

## 10. Validation and Error Handling

- Validates student names.
- Restricts marks to the range of 0–100.
- Accepts only positive roll numbers.
- Handles invalid menu choices.
- Handles database errors.
- Uses parameterized SQL queries.

## 11. Learning Outcomes

This project helped me gain practical knowledge of:

- Python fundamentals and OOP concepts.
- SQL and SQLite database operations.
- CRUD functionality.
- Modular programming.
- Exception handling and input validation.
- File handling and report generation.

## 12. Future Enhancements

- Graphical User Interface (GUI).
- Student attendance management.
- Secure authentication.
- PDF and Excel report generation.


## 13. Project Purpose

Developed as a practical Python project to demonstrate programming skills, database connectivity, problem-solving, and application development.

---

**Thank you for visiting my project!**

