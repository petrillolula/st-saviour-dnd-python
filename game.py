import random
import time
import sys

from player import Player
from player import Final_boss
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
    final_boss = Final_boss()

    print('Your name is ' + player_one.name + ' and your role is ' + player_one.role + '.')
    print('Press enter to roll for your stats.')

    input('Strength:')
    strength = random.randint(5,20)
    draw_d20(strength)

    input('Intelligence:')
    intelligence = random.randint(5,20)
    draw_d20(intelligence)

    input('Dexterity:')
    dexterity = random.randint(5,20)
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
        
    elif direction == "L":
        print_dramatic_text('You decide to brave the woods and begin your long treacherous walk through the forest. You have to maneuver your way through the many trees and vines before you and you stumble through the path at times but this direction seems relatively safe.')
    else:
        print("Invalid choice.")
        sys.exit()


    print('')
    print_dramatic_text('After a grueling walk, you spot a old brick house in the distance. As you approach you notice two collapsed houses seemingly made of straw and sticks beside the brick one. You ignore those and continue towards the last one finding that the lights are on, however, when you reach the door and knock, no one answers. What do you do?')
    print('')
    cottage = input('Do you try to break in (1), go around the back of the house (2), or disregard the house and head back to the forest (3)? Note: You should consider your stats when making this decision.')
    
    print('')
    if cottage == "1":
        if dexterity >= 13:
            print_dramatic_text('First, you attempt to pick the lock and with your great dexterirty you expertly open the door')
            print('')
            print_dramatic_text('The door is now open and you step inside. You find a potion')
            has_silver_blade = True

        elif strength >=13:
            print_dramatic_text('First, you attempt to pick the lock but immediatly discover you do not have the right skills.')
            print_dramatic_text('Next, you attempt to break down the door and with your high strength you easily break it open')
            print('')
            print_dramatic_text('When you enter the cabin you find a potion and leave')
            has_silver_blade =  True

        elif dexterity <=12 and strength <=12:
            print_dramatic_text('First, you attempt to pick the lock but immediatly discover you do not have the right skills.')
            print_dramatic_text('Next, you attempt to break down the door but you are not strong enough and you injure your shoulder as a result')
            player_one.take_damage(10)
            print('')
            print_dramatic_text('Your strength and dexterity stats are too low. You can not pick the lock or break down the door.')
            has_silver_blade = False

    elif cottage == "2":
        if intelligence >= 10:
            print_dramatic_text('You use your high intelligence and find something in the garden')
            has_silver_blade = True
        if intelligence <= 9:
            print_dramatic_text('You look around the back but you dont seem to have the intelligence to find whatever it is you were looking for.')
            print_dramatic_text('As you head back to the forest, you aren\'t paying attention and you trip over a rock and fall on your face')
            player_one.take_damage(10)
            has_silver_blade = False

    elif cottage == "3":  
        print_dramatic_text('You decide not to risk it so you turn away from the cottage and head back on your way.')
        has_silver_blade = False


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
        player_one.take_damage(15)
    elif move_one <= 4:
        print('2...')
        player_one.take_damage(5)
        final_boss.take_damage(10)
    elif move_one <= 6:
        print('3...')
        final_boss.take_damage(15)

    print('')
    print_dramatic_text('Next move.')
    input('Roll a d20 for your next move.')
    move_two = random.randint(1,20)
    draw_d20(move_two)

    if move_two == 1:
        print('1...')
        player_one.take_damage(40)
    elif move_two <= 5:
        print('2...')
        player_one.take_damage(30)
    elif move_two <= 10:
        print('3...')
        player_one.take_damage(20)
        final_boss.take_damage(10)
    elif move_two <= 15:
        print('4...')
        player_one.take_damage(10)
        final_boss.take_damage(20)
    elif move_two <= 19:
        print('5...')
        player_one.take_damage(5)
        final_boss.take_damage(30)
    elif move_two == 20:
        print('6...')
        final_boss.take_damage(40)

    print('')
    print_dramatic_text('She comes at you and you try to dodge')
    input('Roll a d4 for your dodge.')
    move_three = random.randint(1,4)
    draw_d4(move_three)

    if move_three == 1:
        print('You couldnt dodge')
        player_one.take_damage(20)
    elif move_three <= 3:
        print('You moved just barley in time but got grazed')
        player_one.take_damage(10)
    elif move_three == 4:
        print('You dodged succesfully')

    print_dramatic_text('She comes at you again, can you defend yourself?')

    if has_silver_blade == True:
        print_dramatic_text('You suddenly remember the potion you found and use it against her')
        final_boss.take_damage(50)

    if has_silver_blade == False:
        print_dramatic_text('If only you found something in that cottage')
        print_dramatic_text('Oh well, guess that means you need to roll again')
        input('Roll a d6 for your defense.')
        move_four = random.randint(1,6)
        draw_d4(move_four)
        if move_four == 1:
            print('1...')
            final_boss.take_damage(10)
        elif move_four == 2:
            print('2...')
            final_boss.take_damage(20)
        elif move_four == 3:
            print('3...')
            final_boss.take_damage(30)
        elif move_four == 4:
            print('4...')
            final_boss.take_damage(40)

    print_dramatic_text('Both you and the witch are starting to get tired so you need to make one last move.')
    print_dramatic_text('Choose which stat you would like to fight with. Note: choose your highest stat.')
    chosen_stat = input('Strength        Dexterity        Intelligence')
    if chosen_stat == strength:
        print_dramatic_text('')
    elif chosen_stat == dexterity:
        print_dramatic_text('')
    elif chosen_stat == intelligence:
        print_dramatic_text('')
        

