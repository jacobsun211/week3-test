from random import randint

class Player:
    def __init__(self,name,profession):
        self.name = name
        self.profession = profession
        self.HP = 50
        self.speed = randint(5,10)
        self.power = randint(5,10)
        self.armor_rating = randint(5,15)
        self.room = 0


    def speak(self):
        print(f'name of character {self.name}')

    def attack(self):
        damage = randint(0, 6) + self.power
        return damage