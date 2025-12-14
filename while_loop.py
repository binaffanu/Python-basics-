#name = input("Please enter your name: ")
#name = name.capitalize()

#while name == "":
#	print("Name should not be blank")
#	name = input("Please enter your name: ")
#print(f"Welcome {name}")

age = int(input("Please enter your age: "))

while age <= 0:
	print("Invalid age")
	age = int(input("Please enter your age: "))
print(f"You are {age} old, happy birth day to you")
