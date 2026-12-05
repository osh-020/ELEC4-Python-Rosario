# Joshua Soriano Rosario
# IV BSIT B
# P5
# December 5, 2026

student_list = []
file_name = "students.txt"

def load_students():
    try:
        with open(file_name, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    student = {
                        "id": data[0],
                        "name": data[1],
                        "course": data[2],
                        "average": float(data[3])
                    }

                    student_list.append(student)

    except FileNotFoundError:
        print("No existing student records found.")

def save_students():
    with open(file_name, "w") as file:
        for student in student_list:
            file.write(
                student["id"] + "|" +
                student["name"] + "|" +
                student["course"] + "|" +
                str(student["average"]) + "\n"
            )

def add_student():
    print("\n--- ADD STUDENT ---")

    student_id = input("Enter Student ID: ")

    for student in student_list:
        if student["id"] == student_id:
            print("Student ID already exists.")
            return

    name = input("Enter Full Name: ")
    course = input("Enter Course/Section: ")

    if not student_id.strip() or not name.strip() or not course.strip():
        print("Please complete all student information.")
        return

    if "|" in student_id or "|" in name or "|" in course:
        print("The | character is not allowed.")
        return

    try:
        average = float(input("Enter General Average: "))

        if average < 0 or average > 100:
            print("Average must be between 0 and 100.")
            return

        student = {
            "id": student_id,
            "name": name,
            "course": course,
            "average": average
        }

        student_list.append(student)
        save_students()

        print("Student added successfully!")

    except ValueError:
        print("Invalid input. Please enter a number for the average.")

def display_students():
    print("\n--- STUDENT RECORDS ---")

    if len(student_list) == 0:
        print("No student records available.")
    else:
        for student in student_list:
            print("------------------------------")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])

def search_student():
    print("\n--- SEARCH STUDENT ---")

    print("To search for a student you must enter their student number correctly")
    student_id = input("Enter Student ID: ")

    for student in student_list:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])
            return

    print("Student not found.")

def update_student():
    print("\n--- UPDATE STUDENT ---")

    print("To update student information you must first enter their student number correctly")
    student_id = input("Enter Student ID to update: ")

    for student in student_list:
        if student["id"] == student_id:

            print("Student found!")

            name = input("Enter New Full Name: ")
            course = input("Enter New Course/Section: ")

            if not name.strip() or not course.strip():
                print("Please complete all student information.")
                return

            if "|" in name or "|" in course:
                print("The | character is not allowed.")
                return

            try:
                average = float(input("Enter New General Average: "))

                if average < 0 or average > 100:
                    print("Average must be between 0 and 100.")
                    return

                student["name"] = name
                student["course"] = course
                student["average"] = average

                save_students()

                print("Student information updated successfully!")
                return

            except ValueError:
                print("Invalid input. Please enter a number.")

    print("Student not found.")

def main():
    load_students()

    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("[1] Add Student")
        print("[2] Display All Students")
        print("[3] Search Student by ID")
        print("[4] Update Student Information")
        print("[5] Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            print("Thank you for using the program!")
            break
        else:
            print("Invalid choice. Please try again.")


main()
