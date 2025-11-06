import random
from random import randint


class Orc:
    def __init__(self):
        weapons = ["knife","axe","sword"]
        names = ['Azog','Gorbag','Blacktooth grin','Dark Scar','Leering Skull','Wicked Tongue']
        self.name = random.choice(names)
        self.type = "orc"
        self.HP = 50
        self.speed = randint(0,5)
        self.power = randint(10,15)
        self.armor_rating = randint(2,8)
        self.weapon = random.choice(weapons)

    def speak(self):
        print(f'the {self.type} {self.name} is furious!')

    def attack(self):
        damage = randint(0, 6) + self.power
        if self.weapon == 'knife':
            damage *= 0.5
        elif self.weapon == 'axe':
            damage *= 1.5
        return damage

# BONUS
class Boss:
    def __init__(self):
        weapons = ["knife", "axe", "sword"]
        self.name = 'Final boss'
        self.type = "boss"
        self.HP = 55
        self.speed = randint(5, 10)
        self.power = randint(15, 20)
        self.armor_rating = randint(7, 13)
        self.weapon = random.choice(weapons)





