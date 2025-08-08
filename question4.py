class Vehicle:
    def __init__(self, make, model, rental_price_per_day):
        self.make = make
        self.model = model
        self.rental_price_per_day = rental_price_per_day

class Car(Vehicle):
    def __init__(self, make, model, rental_price_per_day,seats):
        super().__init__(make,model, rental_price_per_day)
        self.seats = seats
    def calculate_rental_cost(self, days):
        self.days = days
        rental_cost = days * self.rental_price_per_day
        return f"Rental cost for a {self.make} {self.model} for {days} days is {rental_cost}"


class Motorbike(Vehicle):
    def __init__(self, make, model, rental_price_per_day,engine_capacity):
        super().__init__(make, model, rental_price_per_day)
        self.engine_capacity = engine_capacity
    def calculate_rental_cost(self, days):
        self.days = days
        rental_cost = days * self.rental_price_per_day
        return f"Renal cost for a {self.make} {self.model} for {days} days is {rental_cost}"



car1 = Car("Subaru", "Forester", 3000, 4)
print(car1.calculate_rental_cost(3))
car2 = Car("Tesla", "Ashton", 4000, 4)
print(car2.calculate_rental_cost(2))

bike1 = Motorbike("Honda", "Civic", 1000, 450)
print(bike1.calculate_rental_cost(2))
bike2 = Motorbike("Kawasaki", "Z1", 1500, 750)
print(bike2.calculate_rental_cost(4))
