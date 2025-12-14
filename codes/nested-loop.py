rows = int(input("Enter the numbers of rows: "))
columns = int(input("Enter the numbers of columns: "))
symbols = input("Enter the symbol you want to use: ")

for x in range(rows):
	for y in range(columns):
		print(symbols, end="")
	print()
