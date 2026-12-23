class Student:
    school_name = "ABC School"

    def __init__(self, name):
        self.name = name

    def show(self):  # Instance method
        print(f"Student: {self.name} from {self.school_name}")

    @classmethod
    def change_school(cls, new_name):
        cls.school_name = new_name  # Class variable change
        print(f'NEW SCHOOL NAME IS -> {cls.school_name}')

Student.change_school('svs') # this is equal to Student.change_school(Student,'svs') -> internally

# 📦 Normally, methods are for objects (instances)

# 🏫 But sometimes, we want to write methods for the whole class, not just one object
# That’s where @classmethod comes in.

# 🎯 Simple Summary:
# self → used for an object (student1, student2).

# cls → used for the class (Student). {No need of objects of class}

# SO,NOTE: WHEN WE USE @classmethod IT SEEMS LIKE DECORATOR IT JUST TELLS TO PYTHON ABOUT THIS METHOD WILL BELONGS TO CLASS ITSELF 
# FOR THIS DEVELOPER NO,NEED TO CREATE OBJECT OR WRITE 'self' IN THE HOUSE..

