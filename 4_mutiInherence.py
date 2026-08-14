class People:
    def __init__(self, name, age, nationality):
        self.name = name 
        self.age = age
        self.nationality = nationality

    def get_info(self):
        return self.name, self.age, self.nationality
    

class Employed:
    def __init__(self, charge, salary):
        self.charge = charge
        self.salary = salary

    def work(self):
        print("It is working")


class ArtistEmployed(People, Employed): # This is how we must inherit.
    def __init__(self, name, age, nationality, charge, salary, kind_music):
        People.__init__(self, name,age, nationality)
        Employed.__init__(self, charge, salary)
        self.kind_music = kind_music

    def sing(self):
        print(f"The {self.name} is singing...")


new_artist = ArtistEmployed('pepito',50,'Haitiano','Peluquero',20000,'rock')

list_data = new_artist.get_info()

print(list_data)
new_artist.sing()
        
