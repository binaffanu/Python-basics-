from car import Car
	
car1 = Car("Honda", 2025, "black", True)
car2 = Car("Mercedes ", 2023, "blue-black", False)
car3 = Car("GLK", 2025, "red", False)

print(car1.model, car1.year, car1.color, car1.for_sale)
print(car2.model, car2.year, car2.color, car2.for_sale)
print(car3.model, car3.year, car3.color, car3.for_sale)

car2. start()
car3. stop()

car1. description()
car2. description()