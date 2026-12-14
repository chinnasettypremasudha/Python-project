def get_student_name():
    while True:
        name = input("Enter student name: ").strip()
        if name and all(
            character.isalpha() or character in " -'"
            for character in name
        ):
            return name
        print("Invalid name. Please enter a valid name.")
def get_marks():
    while True:
        try:
            marks = int(input("Enter student marks: "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid integer.")
def get_roll_number():
    while True:
        try:
            roll_number = int(input("Enter roll number: "))
            if roll_number > 0:
                return roll_number
            print("Roll number must be positive.")
        except ValueError:
            print("Please enter a valid integer.")
