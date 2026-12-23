# Python Polymorphism

# Same method name in different classes

class Dog:
    def sound(self):
        print("Dog makes a barking sound.")


class Cat:
    def sound(self):
        print("Cat makes a meowing sound.")


class Cow:
    def sound(self):
        print("Cow makes a mooing sound.")


# Creating objects
animals = [Dog(), Cat(), Cow()]

# Calling the same method
for animal in animals:
    animal.sound()


# Polymorphism using inheritance

class Student:
    def role(self):
        print("I am a student.")


class DataScienceStudent(Student):
    def role(self):
        print("I am a Data Science student.")


student = DataScienceStudent()
student.role()
