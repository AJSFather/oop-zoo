class Animal:
    
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def speak(self):
        return "speak"
    
class Mammal(Animal):
    def __init__(self, name, species, give_birth=True):
        super().__init__(name, species=Mammal)
        self.give_birth = give_birth

    def birth(self):
        return "has given birth"
    
class Bird(Animal):
    def __init__(self, name, species, wingspan):
        super().__init__(name, species=Bird)
        self.wingspan = wingspan

class Reptile(Animal):
    def __init__(self, name, species):
        super().__init__(name, species=Reptile)

    def bask_in_sun(self):
        return "Reptile is basking in the sun"
    
class Primate(Mammal):
    def __init__(self, name, species):
        super().__init__(name, species=Primate)

    def climb_trees(self):
        return "Primate is climbing a tree"
    
class Marsupial(Mammal):
    def __init__(self, name, species):
        super().__init__(name, species=Marsupial)

    def carry_baby(self):
        return "Marsupial is carrying a baby"
    
# reptile1 = Reptile('zippy', 'Gecko')
marsupial1 = Marsupial('Kanga', 'Kangaroo')
# print(marsupial1.birth())
# print(reptile1.bask_in_sun())
print(marsupial1.carry_baby())
