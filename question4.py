class Vehicle:
    def __init__(self, make, model, rental_price_per_day):
        self.make = make
        self.model = model
        self.rental_price_per_day = rental_price_per_day
class Car(Vehicle):
    def __init__(self, make, model, rental_price_per_day,seats):
        super().__init__(make,model, rental_price_per_day)
        self.seats = seats
    def calculate_rental_cost(self):
        days = float(input("Enter the number of days you would like rent the car: "))
        rental_cost = days * self.rental_price_per_day
        return rental_cost


class Motorbike(Vehicle):
    def __init__(self, make, model, rental_price_per_day,engine_capacity):
        super().__init__(make, model, rental_price_per_day)
        self.engine_capacity = engine_capacity
    def calculate_rental_cost(self):
        days = float(input("Enter the number of days you would like rent the bike: "))
        rental_cost = days * self.rental_price_per_day
        return rental_cost



car1 = Car("Subaru", "Forester", 3000, 4)
print(car1.calculate_rental_cost())

bike1 = Motorbike("Honda", "Civic", 1000, 4)
print(bike1.calculate_rental_cost())
