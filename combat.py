#LG, Combat

import random
player_health = (100)
player_moves = ("quick_attack", "static_shock", "wave")
enemy_health = (50)
enemy_moves = ("quick attack", "scratch", "tackle")

quick_attack = 15
static_shock = 20
tackle = 5
scratch = 10

print("A wild mousey has appeared! choose a pokeguy to fight it!")
print("Available Pokemon: Chickapu, Turtley, Lizardo, Plantasaurus")
player_monsters = ("chickapu", "turtley", "lizardo", "plantasaurus")
   

while True:
    player_monster = input("Which Pokeguy do you want?").lower().strip()
    if player_monster in player_monsters:
        print((player_monster), "I Choose You!")
    else:
        print("Invalid Pokeguy")
        
    player_move = input("What move would you like to use?")
    if player_move in player_moves:
        enemy_health - player_move
        print("Mousey was damaged!")
        if enemy_health <= 0:
            print("You defteated Mousey!")
            break

    enemy_move = random.choice(enemy_moves)
    if enemy_move in enemy_moves:
        player_health - enemy_move
        print("Your Pokeguy had been damaged!")
        if player_health <= 0:
            print((player_monster), "Was Defeated! You Lose.")
            break

    
