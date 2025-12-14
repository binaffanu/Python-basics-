myList = ['Abubakar',
          'Zainab',
          'Sawwamah',
          'Musaddiq',
          'Usman',
          'Amina',
          'Maman Sawwamah']

for a in myList: #this loops according to numbers of items
    print(myList)

#Check if item exist in the list
if "Minat" in myList:
    print('Minat is here in the list, and she is the mother')
else:
    print('Minat is absent')

#This len() function print numbers it items available in the list
print(len(myList))

#to add item to existing list append() function
myList.append('Mu\'azzam')

print(myList)


#To add itembinva specific position use insert() followed by index number 
myList.insert(3, 'Minat')

print(myList)

#to rwmove item using specified item use remove()
myList.remove("Mu'azzam")

print(myList)

#to remove a specified index, use pop() function
myList.pop(3)

print(myList)

myList2 = ['Abubakar', 'Zainab', 'Sawwamah', 'Musaddique', 'Usman', 'Amina', 'Maman Sawwamah']
print(myList)

myList.clear()
print(myList)

#to delete list completely use "del" followed by list name
del myList
