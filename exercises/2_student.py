class Student:
	def __init__(self, name, n_ratings):
		self.name = name
		self.n_ratings = n_ratings

	def add_ratings(self):
		ratings_list  = []
		for i in range(self.n_ratings):
			rating = int(input("Ingrese la nota: "))

			while(rating > 20 or rating < 0):
				print("Try again.")
				rating = int(input("Ingrese la nota: "))

			ratings_list.append(rating)
		return ratings_list

	def calculate_average(self):
		ratings = self.add_ratings()
		sum_ratings = 0
		for i in ratings:
			sum_ratings += i
		average = sum_ratings/self.n_ratings
		return average


print('######### SCHOOL ###########')
print('''
1) Insert ratings
2) EXIT
''')

while(True):
	option = int(input("Option: "))
	if(option < 1 or option > 2):
		print('Try again.')
		option = int(input("Option: "))

	if(option == 1):
		name = input("name: ")
		num_ratings = int(input('num of ratings:'))
		if(num_ratings > 10):
			print('Try again')
			num_ratings = int(input('num of ratings:'))

		student = Student(name, num_ratings)
		average = student.calculate_average()
		print(f'''
		Hi! {name} your average is {average}.
		''')
	else:
		print("Thanks to visit this school")
		break
