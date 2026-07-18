class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    
    def Study(self): # The methods need to use the world self, like a param.
        print(f"The student {self.name} is studing...") # we need to use the world self.property.

    def info_student(self):
        return self.name, self.age, self.age

name = input('tell me your name:')
age = input ('tell me your age: ')
grade = int(input ('tell me your grade: '))

while grade < 0 or grade > 6: # validation
    print("the grade is wrong.")
    grade = int(input ('tell me your grade: '))


student = Student(name,age,grade)


student.Study() # call to the methods.
info_of_student = student.info_student()

name, age , grade = info_of_student

print(f"""
    The student:
      name: {name}
      age: {age}
      grade: {grade}
""")
