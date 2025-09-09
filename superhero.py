# Base Superhero Class
class Superhero:
    def __init__(self, name, secret_identity, powers, weakness, energy_level=100):
        self.name = name
        self.secret_identity = secret_identity
        self.powers = powers if isinstance(powers, list) else [powers]
        self.weakness = weakness
        self.energy_level = energy_level
        self._secret_base = "Unknown Location"  # Encapsulated attribute
    
    def use_power(self, power_index=0):
        if self.energy_level <= 0:
            return f"{self.name} is too exhausted to use powers! 💤"
        
        if power_index >= len(self.powers):
            return f"{self.name} doesn't have that power!"
        
        power = self.powers[power_index]
        self.energy_level -= 10
        return f"{self.name} uses {power}! ⚡ (Energy: {self.energy_level}%)"
    
    def rest(self):
        self.energy_level = min(100, self.energy_level + 30)
        return f"{self.name} rests and recovers energy! 🌙 (Energy: {self.energy_level}%)"
    
    def get_secret_base(self):
        return f"Secret base: {self._secret_base}"
    
    def set_secret_base(self, location):
        if len(location) < 3:
            return "Location too short!"
        self._secret_base = location
        return f"Secret base updated to: {location}"
    
    def __str__(self):
        return f"Superhero: {self.name} | Secret Identity: {self.secret_identity} | Powers: {', '.join(self.powers)}"

# Inheritance Example 1: Flying Superhero
class FlyingSuperhero(Superhero):
    def __init__(self, name, secret_identity, powers, weakness, flight_speed, energy_level=100):
        super().__init__(name, secret_identity, powers, weakness, energy_level)
        self.flight_speed = flight_speed  # km/h
        self.powers.append("Flight")  # Add flight to powers
    
    def fly(self, distance_km):
        if self.energy_level <= 0:
            return f"{self.name} is too tired to fly! 😴"
        
        energy_cost = distance_km * 0.5
        if energy_cost > self.energy_level:
            return f"Not enough energy to fly {distance_km}km!"
        
        self.energy_level -= energy_cost
        time_hours = distance_km / self.flight_speed
        return f"{self.name} flies {distance_km}km in {time_hours:.2f} hours! 🛫 (Energy: {self.energy_level:.1f}%)"
    
    def use_power(self, power_index=0):
        # Override parent method with flight-specific behavior
        if power_index < len(self.powers) and self.powers[power_index] == "Flight":
            return f"{self.name} takes off into the sky! 🚀"
        return super().use_power(power_index)

# Inheritance Example 2: Tech-Based Superhero
class TechSuperhero(Superhero):
    def __init__(self, name, secret_identity, powers, weakness, gadgets, energy_level=100):
        super().__init__(name, secret_identity, powers, weakness, energy_level)
        self.gadgets = gadgets if isinstance(gadgets, list) else [gadgets]
        self._invention_level = 1  # Encapsulated attribute
    
    def invent_gadget(self, gadget_name):
        if self.energy_level < 20:
            return f"{self.name} is too tired to invent! 💤"
        
        self.energy_level -= 20
        self.gadgets.append(gadget_name)
        self._invention_level += 1
        return f"{self.name} invents a new gadget: {gadget_name}! 🛠️ (Invention Level: {self._invention_level})"
    
    def use_gadget(self, gadget_index=0):
        if gadget_index >= len(self.gadgets):
            return f"{self.name} doesn't have that gadget!"
        
        gadget = self.gadgets[gadget_index]
        return f"{self.name} uses {gadget}! 🤖"
    
    def get_invention_level(self):
        return f"Invention Level: {self._invention_level}"

# Example Usage for Assignment 1
def demonstrate_superheroes():
    print("🦸‍♂️ SUPERHERO DEMONSTRATION 🦸‍♀️")
    print("=" * 50)
    
    # Create regular superhero
    captain_amazing = Superhero(
        "Captain Amazing", 
        "Clark Kent", 
        ["Super Strength", "Laser Eyes"], 
        "Kryptonite"
    )
    
    # Create flying superhero
    sky_queen = FlyingSuperhero(
        "Sky Queen", 
        "Diana Prince", 
        ["Weather Control", "Telepathy"], 
        "Gold", 
        flight_speed=800
    )
    
    # Create tech superhero
    iron_genius = TechSuperhero(
        "Iron Genius", 
        "Tony Stark", 
        ["AI Assistance", "Energy Blasts"], 
        "Magnets", 
        ["Repulsor Gauntlets", "Jet Boots"]
    )
    
    # Demonstrate functionality
    heroes = [captain_amazing, sky_queen, iron_genius]
    
    for hero in heroes:
        print(f"\n{hero}")
        print(hero.use_power())
        print(hero.rest())
        
        # Demonstrate polymorphism and unique methods
        if isinstance(hero, FlyingSuperhero):
            print(hero.fly(100))
        elif isinstance(hero, TechSuperhero):
            print(hero.invent_gadget("Portable Shield Generator"))
            print(hero.use_gadget())
        
        # Demonstrate encapsulation
        print(hero.get_secret_base())