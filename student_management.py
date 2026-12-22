import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.json")


def load_students():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Could not read existing data. Starting empty.")
        return []


def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=2, ensure_ascii=False)


def find_student(students, student_id):
    return next((student for student in students if student["id"].lower() == student_id.lower()), None)


def integer_input(prompt, minimum, maximum, blank=False):
    while True:
        value = input(prompt).strip()
        if blank and not value:
            return None
        try:
            number = int(value)
            if minimum <= number <= maximum:
                return number
            print(f"Enter a value between {minimum} and {maximum}.")
        except ValueError:
            print("Enter a valid integer.")


def float_input(prompt, minimum, maximum, blank=False):
    while True:
        value = input(prompt).strip()
        if blank and not value:
            return None
        try:
            number = float(value)
            if minimum <= number <= maximum:
                return number
            print(f"Enter a value between {minimum} and {maximum}.")
        except ValueError:
            print("Enter a valid number.")


def add_student(students):
    student_id = input("Student ID: ").strip()
    name = input("Name: ").strip()
    if not student_id or not name:
        print("ID and name cannot be empty.")
        return
    if find_student(students, student_id):
        print("That Student ID already exists.")
        return
    age = integer_input("Age (5-100): ", 5, 100)
    department = input("Department: ").strip() or "General"
    marks = float_input("Marks (0-100): ", 0, 100)
    students.append({"id": student_id, "name": name, "age": age, "department": department, "marks": round(marks, 2)})
    save_students(students)
    print("Student added successfully.")


def view_students(students):
    if not students:
        print("No student records found.")
        return
    print(f"{'ID':<10}{'Name':<22}{'Age':<6}{'Department':<18}{'Marks':<7}")
    print("-" * 70)
    for student in students:
        print(f"{student['id']:<10}{student['name'][:20]:<22}{student['age']:<6}{student['department'][:16]:<18}{student['marks']:<7.2f}")


def search_student(students):
    query = input("Enter ID or name: ").strip().lower()
    matches = [student for student in students if query in student["id"].lower() or query in student["name"].lower()]
    if not matches:
        print("No matching student found.")
        return
    for student in matches:
        print(f"{student['id']} | {student['name']} | Age: {student['age']} | Dept: {student['department']} | Marks: {student['marks']:.2f}")


def update_student(students):
    student = find_student(students, input("Enter Student ID: ").strip())
    if not student:
        print("Student not found.")
        return
    name = input(f"Name [{student['name']}]: ").strip()
    age = integer_input(f"Age [{student['age']}]: ", 5, 100, True)
    department = input(f"Department [{student['department']}]: ").strip()
    marks = float_input(f"Marks [{student['marks']}]: ", 0, 100, True)
    if name:
        student["name"] = name
    if age is not None:
        student["age"] = age
    if department:
        student["department"] = department
    if marks is not None:
        student["marks"] = round(marks, 2)
    save_students(students)
    print("Student updated successfully.")


def delete_student(students):
    student = find_student(students, input("Enter Student ID: ").strip())
    if not student:
        print("Student not found.")
        return
    if input(f"Delete {student['name']}? (y/n): ").strip().lower() == "y":
        students.remove(student)
        save_students(students)
        print("Student deleted successfully.")
    else:
        print("Deletion cancelled.")


def main():
    students = load_students()
    while True:
        print("\n=== Student Management System ===")
        print("1. Add Student\n2. View All Students\n3. Search Student\n4. Update Student\n5. Delete Student\n6. Exit")
        choice = input("Choose an option (1-6): ").strip()
        if choice == "1": add_student(students)
        elif choice == "2": view_students(students)
        elif choice == "3": search_student(students)
        elif choice == "4": update_student(students)
        elif choice == "5": delete_student(students)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
