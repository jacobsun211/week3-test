from random import randint
from core.orc import Orc
from core.goblin import Goblin
from core.player import Player
from game import Game
import random


class Maze:
    @staticmethod
    def create_maze():
        maze = [None, None, None, None, None, None, None]
        for i,room in enumerate(maze):

            chance = randint(0,100)
            if chance >= 60:
                room = Game.choose_random_monster()
            maze[i] = room
        maze.append(Boss())
        return maze

print(Maze.create_maze())