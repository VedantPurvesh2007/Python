class Student:
    school_name = "ABC SCHOOL"  # Static Variable (Class Variable) ->(WHICH WILL BE SAME FOR THE OBJECTS)

    def __init__(self, name):
        self.name = name  # Instance Variable

# Create two objects
s1 = Student("Vedant")
s2 = Student("Riya")

print(s1.school_name)  # Output: ABC SCHOOL
print(s2.school_name)  # Output: ABC SCHOOL

# Changing static variable using class name
Student.school_name = "XYZ SCHOOL"

print(s1.school_name)  # Output: XYZ SCHOOL
print(s2.school_name)  # Output: XYZ SCHOOL
