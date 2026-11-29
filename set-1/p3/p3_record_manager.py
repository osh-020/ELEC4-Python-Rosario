# Joshua Soriano Rosario
# IV BSIT B
# P3
# 11/28/2026

# global array varable to store name
students = []
student_set = set()

 # Add Student
def add_student():
    name = input("Enter student name: ").strip()

    if name == "":
        print("Student name cannot be empty.")

    elif name.lower() in student_set:
        print("Student already exists.")

    else:
        students.append(name)
        student_set.add(name.lower())
        print("Student successfully added!")

# test = add_student()
# print(test)

# Remove Student
def remove_student():
    name = input("Enter student name to remove: ").strip()

    for student in students:
        if student.lower() == name.lower():
            students.remove(student)
            student_set.remove(student.lower())
            print("Student successfully removed!")
            return

    print("Student not found.")

# Search Student
def search_student():
    name = input("Enter student name to search: ").strip().lower()

    found = False

    for student in students:
        if name in student.lower():
            print("Student found:", student)
            found = True

    if found == False:
        print("No matching student found.")


# Display All Students
def display_students():
    if len(students) == 0:
        print("No students recorded.")
    else:
        print("\n===== STUDENT LIST =====")

        sorted_students = sorted(students, key=str.lower)

        for i, student in enumerate(sorted_students, start=1):
            print(f"{i}. {student}")

        print("Total Students:", len(students))

def main():
    while True:
        try:
            print("=====Student Record Manager====\n")
            print("This Program allows you to manage students")
            print("Pls Select actions you want to do")
            print("1. Add Student")
            print("2. Remove Student")
            print("3. Search Student")
            print("4. Display all Student")
            print("5. Exit")

            action = int(input("Enter the number of your Selected Action: "))

            if action == 1:
                add_student()

            elif action == 2:
                remove_student()

            elif action == 3:
                search_student()

            elif action == 4:
                display_students()

            elif action == 5:
                print("Thank you for using the program!")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 5.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")

main()