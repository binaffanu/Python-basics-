def days_of_week(day):
	match day:
		case 1:
			return "Its Sunday"
		case 2:
			return "Its Monday"
		case 3:
			return "Its Tuesday"
		case 4:
			return "Its Wednesday"
		case 5:
			return "Its Thursday"
		case 6:
			return "Ite Friday"
		case 7:
			return "Its Saturday"
		case _:
			return "Invalid day"

day = int(input("Enter the case number: "))
print(days_of_week(day))
