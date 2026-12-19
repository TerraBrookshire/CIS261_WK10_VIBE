from dataclasses import dataclass

FILE_NAME = "students.txt"


#Terra Brookshire
#CIS261
#VIBE Coding


@dataclass
class Student:
    name: str
    student_id: str
    test_scores: list[float]
    average: float
    grade: str


def calculate_average(test1, test2, test3):
    return (test1 + test2 + test3) / 3


def calculate_letter_grade(average):
    """Convert a numeric average to a letter grade."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def get_test_score(test_number):
    while True:
        try:
            score = float(input(f"Enter Test {test_number} score (0-100): "))
        except ValueError:
            print("Enter a valid number.")
            continue

        if 0 <= score <= 100:
            return score
        print("Test score must be between 0 and 100.")


def format_student(student):
    scores = "|".join(f"{score:.2f}" for score in student.test_scores)
    return (
        f"{student.name}|{student.student_id}|{scores}|"
        f"{student.average:.2f}|{student.grade}"
    )


def load_students():
    students = {}
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    raise ValueError(
                        f"Line {line_number} must contain 7 pipe-delimited fields."
                    )

                name, student_id, test1, test2, test3, average, grade = fields
                try:
                    scores = [float(test1), float(test2), float(test3)]
                    saved_average = float(average)
                except ValueError as error:
                    raise ValueError(
                        f"Line {line_number} contains a non-numeric score."
                    ) from error

                if not all(0 <= score <= 100 for score in scores):
                    raise ValueError(
                        f"Line {line_number} contains a score outside 0-100."
                    )
                if not student_id or student_id in students:
                    raise ValueError(
                        f"Line {line_number} has an empty or duplicate student ID."
                    )

                calculated_average = calculate_average(*scores)
                calculated_grade = calculate_letter_grade(calculated_average)
                if f"{calculated_average:.2f}" != f"{saved_average:.2f}":
                    raise ValueError(
                        f"Line {line_number} has an incorrect average."
                    )
                if grade != calculated_grade:
                    raise ValueError(f"Line {line_number} has an incorrect grade.")

                students[student_id] = Student(
                    name, student_id, scores, saved_average, grade
                )
    except FileNotFoundError:
        print("No saved records found. Starting with an empty roster.")

    return students


def save_students(students):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for student_id in sorted(students):
                file.write(format_student(students[student_id]) + "\n")
    except OSError as error:
        print(f"Could not save records to {FILE_NAME}: {error}")
        return
    print(f"Records saved to {FILE_NAME}.")


def add_student(students):
    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return
    if "|" in student_id:
        print("Student ID cannot contain the | character.")
        return
    if student_id in students:
        print("That student ID already exists.")
        return

    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be empty.")
        return
    if "|" in name:
        print("Student name cannot contain the | character.")
        return

    test1 = get_test_score(1)
    test2 = get_test_score(2)
    test3 = get_test_score(3)
    average = calculate_average(test1, test2, test3)
    grade = calculate_letter_grade(average)

    students[student_id] = Student(
        name, student_id, [test1, test2, test3], average, grade
    )
    print(f"Student {name} was added.")
    save_students(students)


def display_student(student):
    print(format_student(student))


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("name|id|test1|test2|test3|average|grade")
    for student_id in sorted(students):
        display_student(students[student_id])


def view_student(students):
    student_id = input("Enter student ID: ").strip()
    student = students.get(student_id)
    if student is None:
        print("Student not found.")
        return
    print("name|id|test1|test2|test3|average|grade")
    display_student(student)


def remove_student(students):
    student_id = input("Enter student ID: ").strip()
    student = students.pop(student_id, None)
    if student is None:
        print("Student not found.")
        return
    print(f"Student {student.name} was removed.")
    save_students(students)


def main():
    try:
        students = load_students()
    except (OSError, ValueError) as error:
        print(f"Could not load records from {FILE_NAME}: {error}")
        return

    actions = {
        "1": ("Add student", lambda: add_student(students)),
        "2": ("View all students", lambda: view_students(students)),
        "3": ("View one student", lambda: view_student(students)),
        "4": ("Remove student", lambda: remove_student(students)),
    }

    while True:
        print("\nStudent Record Manager")
        for choice, (label, _) in actions.items():
            print(f"{choice}. {label}")
        print("5. Exit")

        choice = input("Select an option: ").strip()
        if choice == "5":
            print("Goodbye.")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid option. Choose 1-5.")
        else:
            action[1]()


if __name__ == "__main__":
    main()
