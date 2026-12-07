import random
import time

from player import Player
from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.06):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

if __name__ == '__main__':
    # create character by collecting user input (name + class)
    # print character sheet
    # specify roll that must be beat and enemy initiative by collecting user input
    # any buffs / debuffs?
    # any critical success / failure?

    name = input('Name: ')
    role = input('Role: ')

    player_one = Player(name, role)

    print('Your name is ' + player_one.name + ' and your role is ' + player_one.role + '.')
    print('Press enter to roll for your stats.')

    input('Strength:')
    strength = random.randint(1,20)
    draw_d20(strength)

    input('Intelligence:')
    intelligence = random.randint(1,20)
    draw_d20(intelligence)

    input('Dexterity:')
    dexterity = random.randint(1,20)
    draw_d20(dexterity)

    print(f'Your strength stat is: {strength}')
    print(f'Your intelligence stat is: {intelligence}')
    print(f'Your dexterity stat is: {dexterity}')
    print('')

    print_dramatic_text('You begin your adventure in a gloomy forest, dazed and unsure of how you got there. Two paths appear before you, to the left you see a dirt road leading deeper into a dark eerie forest with no signs of life. The path to the right guides you towards a wooden bridge above a distant ocean to a lively forest.')
    
    direction = input('Do you choose to go left (L) or right (R)? ')
    if direction == "R":
        print_dramatic_text('You begin to walk the bridge, however as you advance you hear faint creaking sounds. With no other option, you continue forward and just as you begin to step your foot off the bridge, the wood beneath you cracks, throwing you downwards straight into the ocean.')
        player_one.take_damage(100)
        exit
    elif direction == "L":
        print_dramatic_text('You decide to brave the woods and begin your long treacherous walk through the forest. You have to maneuver your way through the many trees and vines before you and you stumble through the path at times but this direction seems relatively safe.')
    else:
        print("Invalid choice.")
        exit


    print('')
    print_dramatic_text('After a grueling walk, you spot a old quaint cottage in the distance. As you get closer you notice that the lights are on but when you reach the door and knock, no one answers. What do you do?')
    print('')
    cottage = input('Do you try to break in (1), go around the back of the house (2), or disregard the cottage and head back to the forest (3)?')
    
    print('')
    if cottage == "1":
        if dexterity >= 15:
            print_dramatic_text('First, you attempt to pick the lock and with your great dexterirty you expertly open the door')
            print('')
            print_dramatic_text('The door is now open and you step inside. You find a potiong')
            has_potion = True

        elif strength >=15:
            print_dramatic_text('First, you attempt to pick the lock but immediatly discover you do not have the right skills.')
            print_dramatic_text('Next, you attempt to break down the door and with your high strength you easily break it open')
            print('')
            print_dramatic_text('When you enter the cabin you find a potion and leave')

        elif dexterity <=14 and strength <=14:
            print_dramatic_text('First, you attempt to pick the lock but immediatly discover you do not have the right skills.')
            print_dramatic_text('Next, you attempt to break down the door but you are not strong enough and you injure your shoulder as a result')
            player_one.take_damage(10)
            print('')
            print_dramatic_text('Your strength and dexterity stats are too low. You can not pick the lock or break down the door so you head back to the woods.')

    elif cottage == "2":
        if intelligence >= 12:
            print_dramatic_text('You use your high intelligence and find something in the garden')
        if intelligence <= 11:
            print_dramatic_text('You look around the back but you dont seem to have the intelligence to find whatever it is you were looking for.')
            print_dramatic_text('As you head back to the forest, you aren\'t paying attention and you trip over a rock and fall on your face')
            player_one.take_damage(10)

    elif cottage == "3":  
        print_dramatic_text('You decide not to risk it so you turn away from the cottage and head back on your way.')

    print('')
    print_dramatic_text('As you start your walk again you start to worry that you will ever find your way out. However just as you were about to give up hope, you see a break in the trees and start running towards it. ' \
    'Just as you think you are free, it feels as if you\'ve ran straight into a wall and you fall backwards. When you look up though, you see nothing that could have hit you. Just as you are about to try again a booming voice sounds behind you.')

    #she says something about being trpped forever blah blah blah
    
    print('')
    print_dramatic_text('You know that there is no way out of here if you dont fight her. You know what you must do.')
    input('Roll a d6 for your first move.')
    move_one = random.randint(1,6)
    draw_d6(move_one)

    if move_one <= 2:
        print('1...')
    elif move_one <= 4:
        print('2...')
    else:
        print('3...')
    