class Persona:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_information(self):
        print(f"""
            {self.name}, {self.age}
            """)

    def speak(self):
        print("I'm speaking because I'm a person")

class Student(Persona): # We inherit by passing the class as an argument
    def __init__(self, name, age, degree): # Include all the arguments we need from the previous class plus the new ones,
        super().__init__(name, age) # We only included those from the previous class.
        self.degree = degree # We define the attributes




new_student = Student('kevin',25,5) # Instance
print(new_student.degree) # call to attribute