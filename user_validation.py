username = input("Please enter your username: ")

if len(username) > 12:
	print("The username is too long")
elif not username.find(" ") == -1:
	print("Username must not contain space")
elif not username.isalpha():
	print("Username mus not contain numbers")
else:
	print(f"Hello {username}")

name = "usman"
name = name.capitalize()
print(name)
