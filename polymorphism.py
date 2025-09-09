# Base Animal Class
class Animal:
    def __init__(self, name, habitat):
        self.name = name
        self.habitat = habitat
    
    def move(self):
        return f"{self.name} moves in some way"
    
    def speak(self):
        return f"{self.name} makes a sound"

# Different Animal Types with Polymorphic move() method
class Bird(Animal):
    def move(self):
        return f"{self.name} flies through the air! 🕊️"
    
    def speak(self):
        return f"{self.name} says: Tweet tweet! 🎵"

class Fish(Animal):
    def move(self):
        return f"{self.name} swims gracefully in the water! 🐠"
    
    def speak(self):
        return f"{self.name} says: Blub blub! 💧"

class Mammal(Animal):
    def move(self):
        return f"{self.name} runs on the ground! 🐾"
    
    def speak(self):
        return f"{self.name} makes mammal sounds! 🗣️"

class Snake(Animal):
    def move(self):
        return f"{self.name} slithers silently! 🐍"
    
    def speak(self):
        return f"{self.name} says: Hiss hiss! 🐍"

# Vehicle Classes with Polymorphic move() method
class Car:
    def __init__(self, model, color):
        self.model = model
        self.color = color
    
    def move(self):
        return f"{self.color} {self.model} drives on the road! 🚗"
    
    def honk(self):
        return "Beep beep! 📯"

class Airplane:
    def __init__(self, model, airline):
        self.model = model
        self.airline = airline
    
    def move(self):
        return f"{self.airline} {self.model} flies through the clouds! ✈️"
    
    def announce(self):
        return "Fasten your seatbelts! 🔒"

class Boat:
    def __init__(self, name, type):
        self.name = name
        self.type = type
    
    def move(self):
        return f"{self.name} {self.type} sails on the water! ⛵"
    
    def anchor(self):
        return "Dropping anchor! ⚓"

# Demonstration Function
def demonstrate_polymorphism():
    print("\n🎭 POLYMORPHISM DEMONSTRATION 🎭")
    print("=" * 50)
    
    # Create animals
    animals = [
        Bird("Robin", "Forest"),
        Fish("Goldfish", "Pond"),
        Mammal("Cheetah", "Savannah"),
        Snake("Python", "Jungle")
    ]
    
    print("🐾 ANIMALS MOVING:")
    for animal in animals:
        print(f"- {animal.move()}")
        print(f"  {animal.speak()}")
    
    # Create vehicles
    vehicles = [
        Car("Toyota Camry", "Red"),
        Airplane("Boeing 747", "Delta"),
        Boat("Sea Spirit", "Yacht")
    ]
    
    print("\n🚗 VEHICLES MOVING:")
    for vehicle in vehicles:
        print(f"- {vehicle.move()}")
        # Demonstrate additional methods
        if isinstance(vehicle, Car):
            print(f"  {vehicle.honk()}")
        elif isinstance(vehicle, Airplane):
            print(f"  {vehicle.announce()}")
        elif isinstance(vehicle, Boat):
            print(f"  {vehicle.anchor()}")

# Advanced Polymorphism with Function
def make_it_move(movable_objects):
    """Demonstrates polymorphism by calling move() on different objects"""
    print("\n🌀 MAKING EVERYTHING MOVE!")
    print("=" * 30)
    
    for obj in movable_objects:
        print(f"➡️ {obj.move()}")

# Main Program
if __name__ == "__main__":
    # Run Assignment 1 demonstration
    demonstrate_superheroes()
    
    # Run Assignment 2 demonstration
    demonstrate_polymorphism()
    
    # Advanced polymorphism example
    print("\n" + "="*60)
    
    # Mix animals and vehicles together - they all have move()!
    mixed_objects = [
        Bird("Eagle", "Mountains"),
        Car("Tesla Model S", "Black"),
        Fish("Shark", "Ocean"),
        Airplane("Airbus A380", "Emirates"),
        Snake("Cobra", "Desert"),
        Boat("Titanic", "Cruise Ship")
    ]
    
    make_it_move(mixed_objects)