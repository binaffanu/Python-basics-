#This conitain keywird argument sep, that seperates the print function with the value
#print("1", "2", "3", sep = " N")

#Exercise: a function to generate a phone number
def get_phone(country, area, firstd, lastd):
	return f"{country}-{area}-{firstd}-{lastd}"

#pass the function to phone_no variable
phone_no = get_phone(country="234", area="70", firstd="6607", lastd="9918")

print(phone_no) 
