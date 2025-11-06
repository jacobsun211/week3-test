from random import randint
import random

class Goblin:
    def __init__(self):
        weapons = ["knife", "axe", "sword"]
        names = ['Azog', 'Gorbag', 'Blacktooth grin', 'Dark Scar', 'Leering Skull', 'Wicked Tongue']
        self.name = random.choice(names)
        self.type = "goblin"
        self.HP = 20
        self.speed = randint(5, 10)
        self.power = randint(5, 10)
        self.armor_rating = 1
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

    def run_away(self):
        if self.type == 'goblin':
            if self.HP <= 10:
                chance = randint(0, 100)
                if chance >= 30:
                    print('the goblin has got away!')