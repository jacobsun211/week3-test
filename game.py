from random import randint
from core.orc import Orc,Boss
from core.goblin import Goblin
from core.player import Player
import random

class Game:
    @staticmethod
    def start():
        print("welcome to the dungeon games!")
        player = Game.create_player()
        maze = Maze.create_maze()

        print(maze[7].name)
        while player.room != 8:
            print(f'entering to room {player.room}')
            if Maze.chack_room(player,maze) == 'empty':
                player.room += 1
            else:
                monster = Maze.chack_room(player, maze)
                print(f'you are in room {player.room} this room has {monster.type} named {monster.name}')
                battle_result =  Game.battle(player, monster)
                if battle_result:
                    maze[player.room] = None
                    continue
                else:
                    print('you are dead, better luck next time')
                    break


    @staticmethod
    def show_menu():
        while True:
            answer = input('do you want to keep fighting or quit? (f/q)')
            if answer != 'f' and answer != 'q':
                print('invalid input')
                print(answer)
                continue
            elif answer == 'f':
                return True
            return False

    @staticmethod
    def create_player():
        profession = random.choice(['healer','warrior'])
        player = Player('player',profession)
        if player.profession == 'healer':
            player.HP += 10
        else:
            player.power += 2
        return player

    @staticmethod
    def choose_random_monster():
        monster = random.choice([Orc,Goblin])()
        return monster

    @staticmethod
    def battle(player,monster):
        attacker, defender = Game.decide_first(player, monster)
        while player.HP > 0 and monster.HP > 0:
            if not Game.show_menu():
                break
            print(f'its {attacker.name} turn')
            attacker_dice = Game.roll_dice(attacker)
            if attacker_dice > defender.armor_rating:
                if attacker == monster :
                    damage = Orc.attack(monster)
                else:
                    damage = Player.attack(player)
                defender.HP -= damage
                print(f'{attacker.name} hit {defender.name} for {damage} HP')
            else:
                print(f'MISS\n{attacker.name} roll for {attacker_dice} and {defender.name} has {defender.armor_rating} defense points')

            attacker,defender = defender,attacker
            print(f'state: player HP: {player.HP}\nmonster HP: {monster.HP}' )

        if monster.HP < 0:
            print('player won!')
            return True
        else:
            print('player lost...')
            return False




    @staticmethod
    def roll_dice(attacker):
        dice = randint(0,20)
        dice += attacker.speed
        return dice

    @staticmethod
    def decide_first(player,monster):
        player_dice = randint(0,6) + player.speed
        monster_dice = randint(0,6) + monster.speed
        if monster_dice > player_dice:
            return monster,player
        return player,monster


# BONUS
class Maze:
    @staticmethod
    def create_maze():
        maze = [None, None, None, None, None, None, None,Boss()]
        for i, room in enumerate(maze):
            chance = randint(0, 100)
            if chance >= 60:
                room = Game.choose_random_monster()
            maze[i] = room
        return maze

    @staticmethod
    def chack_room(player,maze):
        if not maze[player.room]:
            return 'empty'
        else:
            return maze[player.room]



Game.start()


#liuglioy7gi