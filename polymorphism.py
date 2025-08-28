# ==============================================
# ACTIVITY 2: POLYMORPHISM CHALLENGE! 🎭
# Animals with move() method
# ==============================================

class Animal:
    """Base class for all animals"""
    
    def __init__(self, name, habitat):
        self.name = name
        self.habitat = habitat
        self.energy = 100
    
    def move(self):
        """Base move method - should be overridden by subclasses"""
        return f"{self.name} moves in some way."
    
    def eat(self, food):
        """Eat to gain energy"""
        self.energy = min(100, self.energy + 20)
        return f"{self.name} eats {food}. Energy: {self.energy}% 🍽️"
    
    def sleep(self):
        """Sleep to restore energy"""
        self.energy = 100
        return f"{self.name} sleeps and restores energy! 💤"
    
    def __str__(self):
        return f"{self.name} the {type(self).__name__} from {self.habitat}"

class Bird(Animal):
    """Birds can fly"""
    
    def __init__(self, name, habitat, wingspan):
        super().__init__(name, habitat)
        self.wingspan = wingspan  # in cm
    
    def move(self):
        """Birds fly"""
        if self.energy >= 5:
            self.energy -= 5
            return f"{self.name} flies through the {self.habitat}! 🕊️ Wingspan: {self.wingspan}cm"
        return f"{self.name} is too tired to fly! Energy: {self.energy}%"
    
    def sing(self):
        """Birds can sing"""
        return f"{self.name} sings a beautiful melody! 🎵"

class Fish(Animal):
    """Fish can swim"""
    
    def __init__(self, name, habitat, fin_count):
        super().__init__(name, habitat)
        self.fin_count = fin_count
    
    def move(self):
        """Fish swim"""
        if self.energy >= 3:
            self.energy -= 3
            return f"{self.name} swims gracefully in the {self.habitat}! 🐠 Fins: {self.fin_count}"
        return f"{self.name} is too tired to swim! Energy: {self.energy}%"
    
    def blow_bubbles(self):
        """Fish can blow bubbles"""
        return f"{self.name} blows bubbles! 💦"

class Mammal(Animal):
    """Mammals can run"""
    
    def __init__(self, name, habitat, leg_count):
        super().__init__(name, habitat)
        self.leg_count = leg_count
    
    def move(self):
        """Mammals run"""
        if self.energy >= 8:
            self.energy -= 8
            return f"{self.name} runs across the {self.habitat}! 🐾 Legs: {self.leg_count}"
        return f"{self.name} is too tired to run! Energy: {self.energy}%"
    
    def give_birth(self):
        """Mammals give live birth"""
        return f"{self.name} gives birth to live young! 👶"

class Reptile(Animal):
    """Reptiles can crawl"""
    
    def __init__(self, name, habitat, length):
        super().__init__(name, habitat)
        self.length = length  # in meters
    
    def move(self):
        """Reptiles crawl"""
        if self.energy >= 4:
            self.energy -= 4
            return f"{self.name} crawls through the {self.habitat}! 🦎 Length: {self.length}m"
        return f"{self.name} is too tired to crawl! Energy: {self.energy}%"
    
    def bask_in_sun(self):
        """Reptiles bask in the sun"""
        return f"{self.name} basks in the warm sun! ☀️"

class Insect(Animal):
    """Insects can crawl or fly"""
    
    def __init__(self, name, habitat, wing_type):
        super().__init__(name, habitat)
        self.wing_type = wing_type
    
    def move(self):
        """Insects move based on wing type"""
        if self.energy >= 2:
            self.energy -= 2
            if self.wing_type == "flying":
                return f"{self.name} flies around the {self.habitat}! 🦋"
            else:
                return f"{self.name} crawls through the {self.habitat}! 🐜"
        return f"{self.name} is too tired to move! Energy: {self.energy}%"
    
    def metamorphosis(self):
        """Insects undergo metamorphosis"""
        return f"{self.name} undergoes metamorphosis! 🐛→🦋"

# Demonstration function
def demonstrate_animals():
    """Demonstrate polymorphism with different animals"""
    print("\n🐾 ACTIVITY 2: ANIMAL POLYMORPHISM DEMONSTRATION")
    print("=" * 60)
    
    # Create different animals
    animals = [
        Bird("Eagle", "mountains", 200),
        Fish("Clownfish", "coral reef", 7),
        Mammal("Cheetah", "savannah", 4),
        Reptile("Komodo", "jungle", 2.5),
        Insect("Butterfly", "garden", "flying"),
        Insect("Ant", "forest", "crawling")
    ]
    
    # Demonstrate polymorphism - same method, different behavior
    for animal in animals:
        print(f"\n{animal}")
        print("-" * 40)
        
        # All animals can move(), but each does it differently
        for i in range(3):  # Move multiple times
            print(f"Move {i+1}: {animal.move()}")
        
        # Show unique abilities based on class
        if isinstance(animal, Bird):
            print(animal.sing())
        elif isinstance(animal, Fish):
            print(animal.blow_bubbles())
        elif isinstance(animal, Mammal):
            print(animal.give_birth())
        elif isinstance(animal, Reptile):
            print(animal.bask_in_sun())
        elif isinstance(animal, Insect):
            print(animal.metamorphosis())
        
        # Common methods
        print(animal.eat("food"))
        print(animal.sleep())
        print(f"Final energy: {animal.energy}%")
        print("-" * 40)

# Run the demonstration
if __name__ == "__main__":
    demonstrate_animals()