#unpacking opererator (*) 
#non-keyword argument (args or any keyword)
#Allow to pass multiple non-keyword arguments
def full_name(*fullname):
	for name in fullname:
		print(fullname, end = " ")

print("Mr.", "Usman", "Haruna", "Usman", "Dala")


#unpacking operator (**)
#keyword argument (kwargs or anything)
#Allows to pass multiple keyword arguments

def print_address(**kwargs):
	for key, kwarg in kwargs.items():
		print(f"{key}: {kwarg}")

print_address(address="Usman Dala", strees = "Nasiru mai shago", phone="07066079918", Houseno="35")
