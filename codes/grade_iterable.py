grade = {"Usman": "A", "Umar": "B","Amina": "C", "yusuf": "D"}

student = input("Please enter student's name: ")
student = student.capitalize()
if student in grade:
	print(f"{student} scores {grade[student]}")
else:
	print(f"{student} was not found")
