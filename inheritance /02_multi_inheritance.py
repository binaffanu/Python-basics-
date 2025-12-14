#Multiple inheritance= inherit from more than one parent class e. g C(A, B) A and b 
#C is a child class, A and B are parent class 

#Parent
class Prey():
	def flee(self):
		print("This animal is fleeing")
	
class Predator():
	def hunt(self):
		print("This animal is hunting")
	
class Rabbit(Prey):
	pass
	
class Hawk(Predator):
	pass
	
class Fish(Prey, Predator):
	pass

rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

#This is inheriting from its parents 
rabbit.flee()
hawk.hunt()
fish.flee()
fish. hunt()
print()

