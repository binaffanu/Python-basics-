#Multiple inheritance= inherit from more than one parent class e. g C(A, B) A and b 
#C is a child class, A and B are parent class 

#Grand parent
class Animal():
	def __init__(self, name):
		self.name = name
		
		
	def eat(self):
		print(f" {self.name} is eating")
		
	def sleep(self):
		print(f" {self.name}  is sleeping")
	
#Parent
class Prey(Animal):
	def flee(self):
		print(f" {self.name}  is fleeing")
	
class Predator(Animal):
	def hunt(self):
		print(f" {self.name}  is hunting")
	
class Rabbit(Prey):
	pass
	
class Hawk(Predator):
	pass
	
class Fish(Prey, Predator):
	pass

rabbit = Rabbit(input("Please assign a name to this rabbit: "))
hawk = Hawk("Hankaka")
fish = Fish(" Kifi")

#This is inheriting from its parents 
rabbit.flee()
hawk.hunt()
fish.flee()
fish. hunt()
print()
#This is inheriting from its grand parents 
rabbit. eat()
rabbit.sleep()
print()
hawk. eat()
hawk. sleep()
print()
fish.eat()
fish.sleep()

