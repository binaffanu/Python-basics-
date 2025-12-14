#A class Animal to be inherited by another classes 
#This is known as parent class or superclass 
class Animal:
	def __init__(self, name):
		self.name = name
		self.is_alive = True 
	
	def eat(self):
		print(f"{self.name} is eating")
		
	def sleep(self):
		print(f"{self.name} is sleeping")
		
		
#Declaring a class to inherit a class Animal 
#this is known as child class or subclass 
class Dog(Animal):
	def speak(self):
		print(f"\n{dog.name} says: WOW-WOW")
	
class Cat(Animal):
	def speak(self):
		print(f"\n{cat.name} says: meow")
	
class Mouse(Animal):
	def speak(self):
		print(f"\n{mouse.name} says:	 nya-nyaa")
	
dog = Dog("Kare")
cat = Cat("Kyanwa")
mouse = Mouse("Bera")

print(dog.name)
print(dog.is_alive)
dog.eat()
dog.sleep()

dog.speak()
cat.speak()
mouse.speak()