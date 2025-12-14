class Student:
    # class variables
    class_year = int(input("Enter the class year: "))
    num_students = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.num_students += 1


students = []   # list to store all students

# first student
name = input("Enter student's name: ")
age = int(input("Enter student's age: "))

student1 = Student(name, age)
students.append(student1)

while True:
    add_student = input("Add another student? (Y/N): ").upper()

    if add_student == "Y":
        name = input("Enter student's name: ")
        age = int(input("Enter student's age: "))

        new_student = Student(name, age)
        students.append(new_student)

    else:
        break

# Output
print("\nList of students:")
for s in students:
    print(s.name, s.age)

print(f"\nMy graduation class of {Student.class_year} has {Student.num_students} students")