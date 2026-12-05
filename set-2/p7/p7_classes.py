# Sabrina Carpenter and Ariana Grande
# IV BSIT B
# P7
# December 5, 2026

class Student:

    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0
        self.set_grade(grade)

    def display_info(self):
        print("------------------------------")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("General Average:", self.__grade)

    def update_info(self, name, course):
        self.name = name
        self.course = course

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if 0 <= grade <= 100:
            self.__grade = grade
            return True
        else:
            print("Invalid grade. Grade must be between 0 and 100.")
            return False


class Subject:

    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print("Subject Code:", self.subject_code)
        print("Subject Name:", self.subject_name)


class Section:

    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print("\n===== SECTION STUDENT LIST =====")
        print("Section:", self.section_name)

        self.subject.display_subject()

        if len(self.students) == 0:
            print("No students available.")
        else:
            for student in self.students:
                student.display_info()


def main():
    print("===== STUDENT MANAGEMENT SYSTEM =====")
    print("This program demonstrates classes and objects.")
    print("Three sample students will be created automatically.")

    subject = Subject("IT101", "Introduction to Computing")

    section = Section("IV BSIT B", subject)

    student1 = Student("2026-001", "Sabrina Carpenter", "BSIT", 90)
    student2 = Student("2026-002", "Ariana Grande", "BSIT", 92)
    student3 = Student("2026-003", "Adrianne Lenker", "BSIT", 85)

    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    print("\n--- UPDATING STUDENT INFORMATION ---")
    print("Updating the information of Student ID 2026-002.")

    student2.update_info("Ariana Grande", "BSIT IV-B")
    student2.set_grade(95)

    print("Student information updated successfully!")

    section.display_students()

    print("\n--- TESTING PRIVATE GRADE VALIDATION ---")
    print("Attempting to set an invalid grade of 105.")

    student1.set_grade(105)

    print("\nProgram completed successfully.")


main()