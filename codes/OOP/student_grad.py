class Student():
#class variable 
	class_year = int(input("Enter the class year: "))
	num_students = 0
	serial_no = 1
	
	def __init__(self, name, age):
		self.serial = Student.serial_no
		self.name = name
		self. age = age
		
		Student.serial_no += 1
		Student.num_students += 1
		
students = []

student1 = Student(input("Enter students name: "), int(input("Enter students age: ")))
students.append(student1)

student_add = True 
while student_add:
	add_student = input(" Add another student? (Y/N"). upper()
	if add_student == 'Y':
		new_student = Student(input("Enter students name: "), int(input("Enter students age: ")))
		students.append(new_student)
	else:
		break

print(f"Graduation List for {Student.class_year} ({Student.num_students}) students")
for list in students:
	print(list.serial, list.name, list.age)
