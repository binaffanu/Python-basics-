class Student:
	
	count= 0
	total_gpa = 0
	
	def __init__(self, name, gpa):
		self.name = name
		self.gpa = gpa
		Student.count += 1
		Student.total_gpa += gpa
		
	#INSTANCE METHOD 
	def get_info(self):
		return f"{self.name} {self.gpa}"
		
	#CLASS METHOD 
	@classmethod
	def get_count(cls):
		return f"Total # of students: {cls.count}"
		
	@classmethod
	def get_average_gpa(cls):
		if cls.count == 0:
			return 0
		else:
			return f"Average gpa: {cls.total_gpa / cls.count:.2f}"
			
student1 = Student("Usman", 3.6)
student2 = Student("Amina", 2.6)
student3 = Student("Musaddiq", 2.26)
student4 = Student("Sawwamah", 3.16)
student5 = Student("Minat", 2.96)


print(Student.get_count())
print(Student.get_average_gpa())

