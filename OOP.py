#Assignment 1: Design Your Own Class! 
#Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
#Add attributes and methods to bring the class to life!
#Use constructors to initialize each object with unique values.
#Add an inheritance layer to explore polymorphism or encapsulation.


class Games:
    def __init__(self, name="Unknown", genre="Unknown", platform="Unknown", rating=0.0, price=0.0, developer="Unknown"):
        # Public attributes
        self.name = name
        self.genre = genre
        self.platform = platform
        self.rating = rating
        self.price = price
        # Private attribute (Encapsulation)
        self.__developer = developer

    def set_details(self, name, genre, platform, rating, price, developer):
        self.name = name
        self.genre = genre
        self.platform = platform
        self.rating = rating
        self.price = price
        self.__developer = developer

    def get_developer(self):
        # Public getter for private attribute
        return self.__developer

    def display_details(self):
        print(f"Game Name: {self.name}")
        print(f"Genre: {self.genre}")
        print(f"Platform: {self.platform}")
        print(f"Rating: {self.rating}")
        print(f"Price: ${self.price:.2f}")
        print(f"Developer: {self.__developer}")

    def is_expensive(self):
        return self.price > 50.0

    def apply_discount(self, percent):
        discount_amount = self.price * (percent / 100)
        self.price -= discount_amount
        if self.price < 0:
            self.price = 0.0
        print(f"New Price after {percent}% discount: ${self.price:.2f}")


# Inheritance + Polymorphism
class MobileGame(Games):
    def __init__(self, name, genre, platform, rating, price, developer="Unknown", in_app_purchases=False):
        # Call parent constructor
        super().__init__(name, genre, platform, rating, price, developer)
        self.in_app_purchases = in_app_purchases

    # Override display_details (Polymorphism)
    def display_details(self):
        super().display_details()
        print(f"In-App Purchases: {'Yes' if self.in_app_purchases else 'No'}")


#Use case
game1 = Games("FIFA 24", "Sports", "PC", 4.5, 60.0, "EA Sports")
mobile_game = MobileGame("Clash of Clans", "Strategy", "Mobile", 4.7, 0.0, "Supercell", True)

print("Normal Game:")
game1.display_details()
print("Is Expensive?", game1.is_expensive())
game1.apply_discount(20)

print("\n Mobile Game:")
mobile_game.display_details()
print("Developer (via getter):", mobile_game.get_developer())

#Activity 2: Polymorphism Challenge! 
#Create a program that includes animals or vehicles with the same action (like move()). However, make each class define move() differently (for example, Car.move() prints "Driving" , while Plane.move() prints "Flying" ).
class animal:
    def move(self):
        print("The animal is moving.")

class Cat(animal):
    def move(self):
        print(" The cat is running across the street.")

class bird(animal):
    def move(self):
        print("The bird is flying in the sky.")

class horse(animal):
    def move(self):
        print("The horce is galloping towards the waterfountain.")

# Polymorphism 
animal = [Cat(), bird(), horse()]

for a in animal:
    a.move()  