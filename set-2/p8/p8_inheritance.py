# Sabrina Carpenter and Ariana Grande
# IV BSIT B
# P8
# December 5, 2026


class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hello! My name is", self.name)
        print("Age:", self.age)


class Student(Person):

    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):
        print("\n--- STUDENT INFORMATION ---")
        print("Hello! I am", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Course:", self.course)


class Teacher(Person):

    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Override introduce method
    def introduce(self):
        print("\n--- TEACHER INFORMATION ---")
        print("Hello! I am", self.name)
        print("Age:", self.age)
        print("Subject:", self.subject)


def main():
    print("===== INHERITANCE AND POLYMORPHISM =====")
    print("This program demonstrates a parent class and two child classes.")
    print("The sample student and teacher objects will be displayed automatically.")

    student1 = Student(
        "Sabrina Carpenter",
        26,
        "2026-001",
        "BS Information Technology"
    )

    student2 = Student(
        "Ariana Grande",
        32,
        "2026-002",
        "BS Information Technology"
    )

    teacher1 = Teacher(
        "Adrianne Lenker",
        34,
        "Programming"
    )

    people = [student1, student2, teacher1]

    print("\n===== PERSON INTRODUCTIONS =====")

    for person in people:
        person.introduce()


main()


# Explanation:
# Inheritance allows the Student and Teacher classes to use the common
# attributes of the Person class. I used super().__init__() to initialize
# the name and age inherited from the parent class. Polymorphism is shown
# when different objects use their own version of the introduce() method.
# Even though the objects are stored in one list, each displays different information.