class Student():
#class variable 
	class_year = 2024 # int(input("Enter the class year: "))
	num_students = 0
	
	def __init__(self, name, age):
		self.name = name
		self. age = age
		Student.num_students += 1
		
student1 = Student(input("Enter students name: "), int(input("Enter students age")))

add_student = input(" Add another student? (Y/N"). upper 

if add_student == 'Y':
	student1 += 1
	continue 

print(student1.name, student1.age)
print(f"My graduation class of {Student.class_year} has {Student.num_students} students")
