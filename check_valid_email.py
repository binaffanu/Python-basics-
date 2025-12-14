email = input("Enter your email: ")

if "@" in email and "." in email:
	print(f"This {email} is a valid email")
else:
	print(f"this {email} is invalid")
