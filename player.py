import random
import sys

# step 1: define your class
class Player:
    # step 2: define data members and types
    # name: str, role: str, health: int, armor: float, is_alive: bool
    # step 3: define our __init__()
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.health = 90
        self.is_alive = True

    def generate_stats(self):
        #player stats
        self.strength = random.randint(1,20)
        self.intelligemce = random.randint(1,20)

    # step 4: defining our supporting functions
    def take_damage(self, damage: int):
        self.health -= damage
        if self.health <= 0:
            self.is_alive = False
            print(f'{self.name} the {self.role} took fatal damage!')
        else:
            print(f'{self.name} the {self.role} took {damage} damage!')

    def pond_boost(self, boost: int):
        self.health += boost
        print(f'{self.name} the {self.role} gained a {boost} health boost!')



class Final_boss:

    def __init__(boss, name: str, role: str):
        boss.health = 100
        boss.is_alive = True

    def take_damage(boss, damage: int):
        boss.health -= damage
        if boss.health <= 0:
            boss.is_alive = False
        else:
            print(f'The Big Bad Wolf took {damage} damage!')
