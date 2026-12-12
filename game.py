import random
import time
import sys

from player import Player
from player import Final_boss
from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.04):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()
#for the end text
def print_ending_text(text: str, delay=0.4):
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
    final_boss = Final_boss(name, role)

    print('Your name is ' + player_one.name + ' and your role is ' + player_one.role + '.')
    print('Press enter to roll for your stats.')
    # each stat the player has is randomized between 6 and 20 and saved to be used in the game later
    input('Strength:')
    strength = random.randint(8,20)
    draw_d20(strength)

    input('Intelligence:')
    intelligence = random.randint(8,20)
    draw_d20(intelligence)

    input('Dexterity:')
    dexterity = random.randint(8,20)
    draw_d20(dexterity)

    print(f'Your strength stat is: {strength}')
    print(f'Your intelligence stat is: {intelligence}')
    print(f'Your dexterity stat is: {dexterity}')
    print('')

    print_dramatic_text('You begin your adventure in a gloomy forest, dazed and unsure of how you got there. As you look around you notice two paths. ')
    print_dramatic_text('To your left, a narrow dirt road winding deeper into the dark and eerie forest. To your right, a wooden bridge that stretches over a vast ocean, leading toward what appears to be a beautiful and lively forest.')
    print('')
    # the player inputs a letter which leads to a corresponding path
    # if the right path kills the player sys.exit() stops the game completely but if the player has a high enough intelligence they can avoid death
    direction = input('If you want to find your way home, you must choose your way forward wisely. Do you follow the left (L) or right (R) path? ').upper()
    print('')
    if direction == "R":
        if intelligence >= 15:
            print_dramatic_text('You are about to cross the bridge when you notice how weathered the wood looks. You step back and decide not to trust the rickety bridge. You turn back and head to the forest.')
        elif intelligence < 15:
            print_dramatic_text('You decide to take the bridge, hoping the lively forest on the other side will be a safer route. However as you make your way across, you begin to hear faint creaking sounds beneath your feet. Before you can react, the wooden boards suddenly crack, sending you straight downwards into the ocean.')
            player_one.take_damage(100)
            print_ending_text('THE END')
            sys.exit()
    elif direction == "L":
        print_dramatic_text('You decide to brave the woods and begin your long journey through the forest. As you make your way along the path, you maneuver your way around the many trees and vines without much trouble, this direction seems relatively safe. However, you begin to notice strange footprints scattered throughout the dirt path.')
    else:
        print("Invalid choice.")
        sys.exit()

    print('')
    print_dramatic_text('After a grueling walk through the forest, you spot a small weathered cabin in the distance. As you approach, you notice deep scratches along the outside and strange footprints once again, this time leading up to the entrance. The windows are dark and the cabin seems to be abandoned but you cautiously approach the door and knock. There is no answer. But maybe something inside could help you on your journey. What do you do?')
    print('')
    cottage = input('Do you 1) try to break in, 2) go around the back of the cabin, or 3) disregard the house and head back to the forest (3)? Note: You should consider your stats when making this decision. ')
    # when the input for cottage is each number the if statements determine if the players random stats are enough to gain the blade which is kept in a bool value
    print('')
    if cottage == "1":
        if dexterity >= 14:
            print_dramatic_text('You first examine the doors lock carefully and you manage to expertly pick it using your dexterity.')
            print_dramatic_text('Slowly pushing open the door, you step into the dusty cottage. The room is filled with old furniture and hunting equipment. After a long search you discover a small silver blade hidden inside of an old wooden chest. You take it with you, hoping it will come in handy')
            has_silver_blade = True

        elif strength >=14:
            print_dramatic_text('First, you attempt to pick the lock but quickly realize you do not have the necessary skills.')
            print_dramatic_text('Instead, you decide to force the door open and after a few attempts, using your strength, you break it open.')
            print_dramatic_text('You step into the dusty cottage. The room is filled with old furniture and hunting equipment. After a long search you discover a small silver blade hidden inside of an old wooden chest. You take it with you, hoping it will come in handy')
            has_silver_blade =  True

        elif dexterity <=13 and strength <=13:
            print_dramatic_text('First, you attempt to pick the lock but quickly realize you do not have the necessary skills.')
            print_dramatic_text('Frustrated, you try to force the door open but you are unable to break through. After many unsuccessful attempts, you strain your shoulder. With no other way inside, you give up and return to the forest.')
            player_one.take_damage(10)
            print('')
            print_dramatic_text('Your strength and dexterity stats are too low. You cannot pick the lock or break down the door.')
            has_silver_blade = False

    elif cottage == "2":
        if intelligence >= 15:
            print_dramatic_text('You decide to investigate the area surrounding the cottage rather than forcing your way in. As you make your way around the back, you see an overgrown garden and an old storage shed. You enter the shed and your eyes catch on a loose floorboard, under which you discover a silver blade. You take it, hoping it will come in handy as you head back to the forest.')
            has_silver_blade = True
        if intelligence <=14:
            print_dramatic_text('You search the area behind the cottage but you find nothing that could be of use to you. You wander around but after a while come to the conclusion that you do not have the skills needed to find what you are looking for.')
            print_dramatic_text('Frustrated, you give up and head back to the forest. But as you turn around, you trip over a moss covered tree root and fall to the ground, injuring yourself.')
            player_one.take_damage(10)
            has_silver_blade = False

    elif cottage == "3":  
        print_dramatic_text('You decide that entering the abandoned cottage is too risky. You turn away and continue deeper into the forest.')
        has_silver_blade = False

    else:
        print("Invalid choice.")
        sys.exit()
    print('')
    # two dice rols are made and if they are equal to eachother then the player is given a boost to their overall health
    print_dramatic_text('While you get back on your journey to escape the forest, you stumble upon a beautiful glistening pond. You don\'t understand why but you feel compelled to walk further. Just by getting closer to the pond you feel stronger somehow, it appears as if this pond could benefit you greatly. Curious, you reach out your hands in a cup and gather water to sip from.')
    input('Roll two d4\'s to determine if this magical pond may help you. You must roll doubles to gain an advantage.')
    d1 = random.randint(1,4)
    d2 = random.randint(1,4)
    draw_d4(d1)
    draw_d4(d2)
    if d1 == d2:
        print_dramatic_text('As you bring the water up to your lips and take a sip, you feel a great mysical element in your hands. When you finish the water you feel as though nothing had happened but after a moment you feel a pull in your chest and look down to see a blinding light coming from inside you. As the light dwindles, you feel stonger, as if you could do anything. After a moment of basking in the feeling you stand up and get back on your way with a renewed determination ')
        player_one.pond_boost(20)
    else:
        print_dramatic_text('You bring the water up to your lips and take a sip. When you finish the water you feel as though nothing had happened. You wait a moment expecting a burst of energy to appear but it seems as if you were wrong about this pond. You stand up still curious about what you felt before and turn back to the trail.')

    # each move with a dice is randomized and if the roll is less than or equal to a given value damage is taken from the player or wolf
    # a players damage is tracked through the player class in player.py
    print('')
    print_dramatic_text('As you leave the pond and continue deeper into the forest, the trees grow closer together, blocking out even more sunlight. Suddenly you hear a low growl coming from somewhere behind you. You turn around, only to find an enormous wolf standing directly behind you. It slowly approaches and before you have time to react it lunges towards you, leaving you no choice but to fight.')    
    print('')
    input('Roll a d6 for your first move.')
    move_one = random.randint(1,6)
    draw_d6(move_one)

    if move_one <= 2:
        print_dramatic_text('You attempt to strike the wolf, but it quickly dodges your attack and knocks you backwards.')
        player_one.take_damage(20)
    elif move_one <= 4:
        print_dramatic_text('You manage to land a hit against the wolf, but it retaliates before you can move out of its way.')
        final_boss.take_damage(15)
        player_one.take_damage(10)
    elif move_one <= 6:
        print_dramatic_text('You quickly dodge the wolf\'s attacks and land your own strike against it.')
        final_boss.take_damage(20)
    print('') # after health is subtracted the player and wolfs health is printed as until either is equal to or less than zero
    print(f'The Big Bad Wolf\'s current health is: {final_boss.health} and {player_one.name}\'s health is: {player_one.health}')
    print('')
    print_dramatic_text('The wolf quickly prepares to attack again.')
    print('')

    input('Roll a d20 for your next move.')
    move_two = random.randint(1,20)
    draw_d20(move_two)
    if move_two == 1:
        print_dramatic_text('You completely mess up your attack. The wolf takes advantage of this and hits you right across your head, knocking you backwards.')
        player_one.take_damage(40)
    elif move_two <= 5:
        print_dramatic_text('You attempt to attack the wolf but it easily counters your attack, clawing at your stomach.')
        player_one.take_damage(30)
    elif move_two <= 10:
        print_dramatic_text('You manage to land a small hit to the wolf but it quickly counters your attack as it claws at you.')
        final_boss.take_damage(20)
        player_one.take_damage(20)
    elif move_two <= 15:
        print_dramatic_text('You land a hard hit against the wolf but it counters your attack, kicking you backwards.')
        player_one.take_damage(10)
        final_boss.take_damage(25)
    elif move_two <= 19:
        print_dramatic_text('You catch the wolf off guard and land a powerful hit. It stumbles backwards, struggling to regain its balance.')
        final_boss.take_damage(30)
    elif move_two == 20:
        print_dramatic_text('With perfect timing, you deliver a powerful attack. The wolf stumbles back with a loud growl.')
        final_boss.take_damage(40)
    print('')
    print(f'The Big Bad Wolf\'s current health is: {final_boss.health} and {player_one.name}\'s health is: {player_one.health}')

    print('')
    print_dramatic_text('The wolf comes at you once again and you attempt to dodge.')
    input('Roll a d4 for your dodge.')
    move_three = random.randint(1,4)
    draw_d4(move_three)

    if move_three == 1:
        print_dramatic_text('You can\'t even begin to move out of the way before the wolf claws at you, your reaction much too slow to avoid harm.')
        player_one.take_damage(25)
    elif move_three <= 3:
        print_dramatic_text('You manage to dodge out of the way just in time to avoid terrible injury, but the wolf\'s claw still grazes you as it lunges.')
        player_one.take_damage(15)
    elif move_three == 4:
        print_dramatic_text('You dodged the wolf successfully, moving out of the way before the wolf\'s claw can touch you.')
    print('')
    print(f'The Big Bad Wolf\'s current health is: {final_boss.health} and {player_one.name}\'s health is: {player_one.health}')
    print('')
    print_dramatic_text('The wolf comes at you again, is there something you can use to defend yourself?')
    print('')
    # if the player takes too much damage and their health is less than or equal to zero the players game ends with sys.exit() because the wolf defeated them
    if player_one.health <= 0:
        print_dramatic_text('You have run out of health. The wolf has defeated you.')
        print_ending_text('THE END')
        sys.exit()
    # if the blade was set to true at the cottage then the player can attack the wolf but if it is still false they must take another move
    if has_silver_blade == True:
        print_dramatic_text('You suddenly remember the silver blade you discovered earlier in the cottage. You grip the blade and swing it at the wolf with all your strength. The wolf lets out a pained howl as the attack lands.')
        final_boss.take_damage(40)

    if has_silver_blade == False:
        print_dramatic_text('If only you found something that you could use near that cottage. With nothing else, you fight with your hands once again.')
        input('Roll a d4 for how well your defense lands.')
        move_four = random.randint(1,4)
        draw_d4(move_four)
        if move_four == 1:
            final_boss.take_damage(10)
        elif move_four == 2:
            final_boss.take_damage(15)
        elif move_four == 3:
            final_boss.take_damage(20)
        elif move_four == 4:
            final_boss.take_damage(25)
    print('')
    print(f'The Big Bad Wolf\'s current health is: {final_boss.health} and {player_one.name}\'s health is: {player_one.health}')
    # if the wolfs health is less than or equal to zero the game skips the next battle as the plauer already won and the game ends
    if final_boss.health <= 0:
        print_dramatic_text('You manage to defeat the Big Bad Wolf. It lets out a loud growl before it collapses to the ground. The forest becomes quiet once more and as you catch your breath you notice a narrow path opening between the trees. You have finally found your way out of the forest.')
        print_ending_text('THE END')
        sys.exit()

    print('') # the player types which stat they choose and .lower ensures that capitilization will not effect the outcome
    print_dramatic_text('Both you and the wolf are losing energy and health so you need to make one last move.')
    print_dramatic_text('Choose which stat you would like to fight with. Note: choose your highest stat.')
    chosen_stat = input('Strength        Dexterity        Intelligence:   ').lower()
    print('')
    if chosen_stat == "strength":
        print_dramatic_text('You decide to rely on your physical strength. Gathering all of the power you have left, you charge towards the wolf and deliver your final blow.')
        if strength <= 10:
            final_boss.take_damage(10)
            player_one.take_damage(10)
        elif strength  <= 15: 
            final_boss.take_damage(15)
            player_one.take_damage(5)
        elif strength <= 20:
            final_boss.take_damage(25)
    elif chosen_stat == "dexterity":
        print_dramatic_text('You decide to rely on your agility and quick reflexes. You wait for the wolf to make a move and prepare to strike at the perfect moment.')
        if dexterity <= 10:
            final_boss.take_damage(10)
            player_one.take_damage(10)
        elif dexterity  <= 15: 
            final_boss.take_damage(15)
            player_one.take_damage(5)                                
        elif dexterity <= 20:
            final_boss.take_damage(25)   
    elif chosen_stat == "intelligence":
        print_dramatic_text('You decide to rely on your intelligence. Observing the wolf\'s attacks, you put together a plan to finally outsmart the wolf and put it in motion.')
        if intelligence <= 10:
            final_boss.take_damage(10)
            player_one.take_damage(10)
        elif intelligence  <= 15: 
            final_boss.take_damage(15)
            player_one.take_damage(5)
        elif intelligence <= 20:
            final_boss.take_damage(25)
    else:
        print("Invalid choice.")
        sys.exit()       

    if player_one.health <= 0:
        print_dramatic_text('You have run out of health. The wolf has defeated you.')
        print_ending_text('THE END')
        sys.exit()

    print('')
    print(f'The Big Bad Wolf\'s current health is: {final_boss.health} and {player_one.name}\'s health is: {player_one.health}')
    print('')
    # if the player depletes the wolfs health to less than 20 they win but if the wolf still has a lot of health then the player loses
    if final_boss.health >= 21:
        print_dramatic_text('You attempt to make one final move, but the wolf proves too powerful. Your strength begins to fade and you realize that you cannot continue fighting. The wolf is victorious and the forest grows silent once more.')
        print_ending_text('THE END')
    else:
        print_dramatic_text('With one final attack, you manage to defeat the Big Bad Wolf. It lets out a loud growl before it collapses to the ground. The forest becomes quiet once more and as you catch your breath you notice a narrow path opening between the trees. You have finally found your way out of the forest.')
        print_ending_text('THE END')
