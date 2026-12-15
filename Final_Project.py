#Lincoln Girot, Final Project

import random

player_health = 300
enemy_health = 100
boss_health = 500

player_luck = 50 #increases chances of finding hidden items
player_strength = 25 #determines damage
player_hunger = 100 #player fails if this reaches 0


def display_stats():
     
    print(f"health = {player_health}")
    print(f"luck = {player_luck}")
    print(f"strength = {player_strength}")

items = ["bag of chips", "granola bar", "banana"]

player_display = input("stats").lower().strip()

if player_display == ("stats"):
    display_stats()

leave = False 
while leave is False:
    print("You wake up in a yellow room with fluorescent lights buzzing there is a door in front of you, would you like to leave?")
    
    answer = input(". ").lower().strip()
    if answer == "yes":
            leave = True
            print("You open the door and leave the room.")
    else:
         print("It looks like you cant do anything else in this room.")
    

leave = False
door2 = False
chips_eaten = False
print("The door leads to another yellow room, there are 2 doors and something lying on the ground near the corner.")
while leave is False:
    if chips_eaten == False and door2 == False:
        print("Options: (investigate), (door1), (door2)")
    if chips_eaten == True and door2 == False:
         print("Options: (door1), (door2)")
    if chips_eaten == True and door2 == True:
        print("Options: (yes), (no)")
    if chips_eaten == False and door2 == True:
        print("Options: (yes), (no)")
    answer = input(". ").lower().strip()
    if answer == "investigate":
        print("You investigate the object in the corner, it is a", random.choice(items), "you pick it up and eat it.")
        player_luck = 80
        chips_eaten = True
    elif answer == "door1":
        leave = True
        print("You walk through the door into the next room.")
    elif answer == "door2":
        leave = False
        door2 = True
        print("You open the door and enter a dark room, you get an uneasy feeling and then hear something behind one of the many doors in the room would you like to continue on?")
    elif answer == "yes":
             leave = True
    elif answer == "no":
             leave = False
             door2 = False
             print("you turn back around.")
    else:
        print("Invalid Answer.")

leave = False
combat = False
player_turn = True
while leave is False:
    print("You walk into another yellow room with no doors, there is a cabinet next to one of the walls.")
    if player_luck < 100:
         combat = True
    print("You walk towards the shelf but hear something behind you, You spin around and see a vaguely humanoid creature phase through the wall, it awkwardly stumbles towards you.")
    while combat is True:
            if player_turn is True:
                print("Options: (punch) (kick)")
                answer = input(". ").lower().strip() 
                if answer == "punch" or answer == "kick":
                    print("You hit the creature and it falls backwards")
                    enemy_health -= player_strength
                player_turn = False
            if player_turn is False and enemy_health > 0:
                print("The creature stumbles towards you and swipes at you.")
                player_health -= 25
                player_turn = True

            if enemy_health <= 0:
                print("You hit the creature and it stumbles backwards onto the floor, completely still")
                print("You gained extra fighting ability")
                player_strength = 200
                player_health = 300
                combat = False

            if player_health <= 0:
                print("The creature lunges at you and you are not able to fight it off.")
                print("You Died")
                exit()
                combat = False
                break
    leave = True

leave = False
combat = False
player_turn = True
while leave is False:
    print("You step over the fallen creature towards the wall it phased through, you touch the wall and your hand phases through, you decide to step fully in.")
    print("You step in and see a towering humanoid figure twice as tall as the previous one, its wearing a pirate hat, it turns towards you to reveal its mangled face and then lumbers towards you.")
    combat = True
    while combat is True:
            if player_turn is True:
                print("Options: (punch) (kick)")
                answer = input(". ").lower().strip() 
                if answer == "punch" or answer == "kick":
                    print("You hit the creature and it stumbles back")
                    boss_health -= player_strength
                player_turn = False
            if player_turn is False and boss_health > 0:
                print("The creature lumbers towards you and swipes its long arms at you, you go flying backwards.")
                player_health -= 50
                player_turn = True

            if boss_health <= 0:
                print("You realize the creature has a pirate peg leg, you kick at it and it snaps, the creature falls to the ground, no longer moving.")
                print("You Win!")
                combat = False
                break
                exit()

            if player_health <= 0:
                print("You attempt to fight back but the creature picks you up with its long arms and throws you.")
                print("You Died")
                exit()
                combat = False
    leave = True

