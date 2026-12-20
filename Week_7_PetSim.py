class Pet:
    def __init__(self, name, species, hunger = 100, happiness = 100, energy = 100, age = 0):
        self.name = name
        self.species = species
        self.hunger = hunger
        self.happiness = happiness
        self.energy = energy
        self.age = age
        self.is_alive = True
        

    def __str__(self):
        return f"{self.name} is a {self.age}-year-old {self.species}."
    def feed(self, amount):
        self.hunger = min(self.hunger + amount, 100)
        print(f"{self.name} has been fed. Hunger is now {self.hunger}.")
    def play(self, amount):
        self.happiness = min(self.happiness + amount, 100)
        self.energy = max(self.energy - amount, 0)
        print(f"{self.name} played. Happiness is now {self.happiness}, Energy is now {self.energy}.")
    def sleep(self, amount):
        self.energy = min(self.energy + amount, 100)
        print(f"{self.name} slept. Energy is now {self.energy}.")
    def display_status(self):
        print(f"{self.name}'s Status: Hunger: {self.hunger}, Happiness: {self.happiness}, Energy: {self.energy}, Age: {self.age}")
    def age_up(self):
        self.age += 1
        self.hunger = max(self.hunger - 10, 0)
        self.happiness = max(self.happiness - 5, 0)
        self.energy = max(self.energy - 5, 0)
        print(f"{self.name} has aged up! Age is now {self.age}. Hunger: {self.hunger}, Happiness: {self.happiness}, Energy: {self.energy}")
        if self.hunger <= 0 or self.happiness <= 0 or self.energy <= 0:
            self.is_alive = False
            print(f"{self.name} has passed away.")
