#using super function to extend functionality of the inherited method 

#Super Class 
class Shape:
	def __init__(self, color, is_filled):
		self.color = color 
		self.is_filled = is_filled
		
	#Extending functionality 
	def description(self):
		print(f"The color is {self.color} and {'Filled' if self.is_filled else 'Not-filled'}")
	
class Circle(Shape):
	def __init__(self, color, is_filled, radius):
		super().__init__(color, is_filled) #function that inherited from class Shape
		self.radius = radius
	
class Square(Shape):
	def __init__(self, color, is_filled, width):
		super().__init__(color, is_filled) #function that inherited from class Shape
		self.width = width
	
	
class Rectangle(Shape):
	def __init__(self, color, is_filled, length, height):
		super().__init__(color, is_filled) #function that inherited from class Shape
		self.length = length
		self.height = height 
	
circle = Circle("red", True, 5)
square = Square("Blue", True, 6)
rectangle=Rectangle("Blue", True, 5, 6)

#print()
#print("Circle")
#print(f"Color: {circle.color}\n Is filled?: {circle.is_filled} \n Radius: {circle.radius}")

#print()
#print(" Square")
#print(f"Color: {square.color}\n Is filled?: {square.is_filled} \n Width: {square.width}")

#print()
#print (" Rectangle")
#print(f"Color: {rectangle.color}\n Is filled?: {rectangle.is_filled} \n Length: {rectangle.length} \n Height: {rectangle.height}")
#print()

Circle.description

