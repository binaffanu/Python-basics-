myList = ['Usman', 'Amina', 'Musaddiq', 'Sawwamah',
          'Abubakar',
          'Zainab',
          'Haruna']

print(myList)

#this print functions print the index from the list
print(myList[2])

#negative index starts printing from last to first
print(myList[-2])
print(myList[-1])

#Choose range to start from and end to
print(myList[1:5]) # it will include the starting but exclude the ending

#print from beggining to the range
print(myList[:5])

#print from starting range to ending
print(myList[3:])

#this changes the value of selected index
myList[6] = "to-be-born"

print(myList)
