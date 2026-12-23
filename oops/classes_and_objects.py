# Python Object-Oriented Programming (OOP)

# Creating a class
class Student:

    # Constructor
    def __init__(self, name, course, cgpa):
        self.name = name
        self.course = course
        self.cgpa = cgpa

    # Method
    def display_details(self):
        print("Name:", self.name)
        print("Course:", self.course)
        print("CGPA:", self.cgpa)

    def study(self):
        print(self.name, "is studying Python.")


# Creating objects
student1 = Student("Adityaraj", "Data Science", 10.0)
student2 = Student("Rahul", "Computer Science", 9.2)

# Calling methods
print("Student 1 Details:")
student1.display_details()
student1.study()

print("\nStudent 2 Details:")
student2.display_details()
student2.study()


# Inheritance
class GraduateStudent(Student):

    def research(self):
        print(self.name, "is working on a research project.")


student3 = GraduateStudent("Amit", "Data Science", 9.5)

print("\nGraduate Student Details:")
student3.display_details()
student3.research()
