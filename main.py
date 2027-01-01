# Welcome to loop Dev environment. (made by vekn)
# Use https://pythononline.net/ to test the game.
# I recomend having microsofts  python extension and any python snippet extension.
#                  ^ (note it will not work in the web version of VScode)
import time

stick_attack = 5
slimy_sword_attack = 8
slimy_greatsword_attack = 11
jonah_stick_attack = 500
slime2_defeated = False

inventory = {"empty_1", "empty_2", "empty_3", "empty_4", "empty_5"}

player_health = 100
weapon_damage = stick_attack
weapon = stick_attack
gold = 0
username = "???"
slime_health = 20
slime_attack = 3
slime1_defeated = False




print("welcome to [GAME NAME]")
print("An RPG? or maybe im making it a Rpougelike idk")
time.sleep(0.5)
while input("Press Enter to start the game... ") != "":
    print("Just press Enter without typing anything.")
    print("Game started!")
print(" ")
time.sleep(0.5)
username = input("Enter your username: ").strip()

if username.lower() == "jonahdingus":
    print("Wow such a amazing name, HI JONAHHH.")
    time.sleep(0.5)
    weapon = "Jonah Stick"
    print ("-You equipped JONAH STICK. (SUPER STRONG)")
    time.sleep(0.5)
    weapon_damage = jonah_stick_attack
    gold += 100
else:
    print(f"Welcome, {username}!")






time.sleep(1)
print ("(You wake up on a damp dungeon floor.)")
time.sleep(0.5)
print ("(Before you can even think of hy you here you see a SLIME running at you)")
time.sleep(0.5)
print ("(You pick up a STICK to use a weapon)")
time.sleep(0.5)
print ("-Stick equiped")
time.sleep(1)

print("You are now in battle with a SLIME!(1/5)")
time.sleep(0.5)
def fight(player_hp, slime_hp):
    time.sleep(1)

    while slime_hp > 0 and player_hp > 0:
        # Player's turn
        slime_hp -= weapon_damage
        print(f"You attack the SLIME with your {weapon} for {weapon_damage} damage!")
        time.sleep(0.5)
        print(f"The SLIME has {max(0, slime_hp)} health left.")
        time.sleep(1)
        print ("------------------------")
        if slime_hp <= 0:
            time.sleep(0.5)
            print("You defeated the [1/5] SLIME(s)!")
            break

        # Slime's turn
        player_hp -= slime_attack
        player_hp = max(0, player_hp)
        time.sleep(0.5)
        print(f"The SLIME attacks you for {slime_attack} damage!")
        time.sleep(0.5)
        print(f"Your health is now {player_hp}.")
        time.sleep(1)
    print ("------------------------")
    return player_hp, slime_hp


# Run the battle and save the results
player_health, slime_health = fight(player_health, slime_health)

if player_health <= 0:
    print("-You were defeated...")
else:
    print ("1")
    choice = input("-Do you want to pick up [SLIMY SWORD + 8Dmg]? (y/n) ").strip()
    slime_health = 20
if choice == "y":
    # Code for choice 1
    weapon = "slimy_sword"
    weapon_damage = slimy_sword_attack
    print (f"TESTING {weapon_damage}")
elif choice == "n":
    print (f"-You keep your {weapon}.")
elif choice == "3":
    # Code for choice 3
    print(f"-Health : {player_health}")
    print(f"-Gold : {gold}")
    print(f"-Weapon : {weapon}")
else:
    print("-Invalid choice. Please enter y/n")

time.sleep(0.5)

print("-Choose an option:")
print("-1. Look in your inventory")
print("-2. Fight the next monster")
print("-3. Check stats")
time.sleep(0.5)




choice = input("Enter 1, 2, or 3: ").strip()

if choice == "1":
    # Code for choice 1
    print(inventory)
elif choice == "2":
    # Code for choice 2
    slime1_defeated = True
elif choice == "3":
    # Code for choice 3
    print(f"Health : {player_health}")
    print(f"Gold : {gold}")
    print(f"Weapon : {weapon} ")
else:
    print("Invalid choice. Please enter 1, 2, or 3.")



if slime1_defeated:
    time.sleep(0.5)
    slime_health = 20

print("You are now in battle with a SLIME! (2/5)")
time.sleep(0.5)
def fight(player_hp, slime_hp):
    time.sleep(1)

    while slime_hp > 0 and player_hp > 0:
        # Player's turn
        slime_hp -= weapon_damage
        print(f"You attack the SLIME with your {weapon} for {weapon_damage} damage!")
        time.sleep(0.5)
        print(f"The SLIME has {max(0, slime_hp)} health left.")
        time.sleep(1)
        print ("------------------------")
        if slime_hp <= 0:
            time.sleep(0.5)
            print("You defeated the [2/5] SLIME(s)!")
            break

        # Slime's turn
        player_hp -= slime_attack
        player_hp = max(0, player_hp)
        time.sleep(0.5)
        print(f"The SLIME attacks you for {slime_attack} damage!")
        time.sleep(0.5)
        print(f"Your health is now {player_hp}.")
        time.sleep(1)
    print ("------------------------")
    return player_hp, slime_hp


# Run the battle and save the results
player_health, slime_health = fight(player_health, slime_health)

if player_health <= 0:
    print("-You were defeated...")
else:
    print ("-The SLIME droped a ELIXIR OF HEALTH (Health maxed)")
    player_health = 100
    
    choice = input("-Do you want to pick up [SLIMY SWORD + 8Dmg]? (y/n) ").strip()

if choice == "y":

    weapon = "slimy_sword"
    weapon_damage = slimy_sword_attack
    print (f"TESTING {weapon_damage}")
elif choice == "n":
    print (f"-You keep your {weapon}.")

else:
    print("-Invalid choice. Please enter y/n")
    
time.sleep(1)
print("-Choose an option:")
print("-1. Look in your inventory")
print("-2. Fight the next monster")
print("-3. Check stats")
time.sleep(0.5)




choice = input("Enter 1, 2, or 3: ").strip()

if choice == "1":
    # Code for choice 1
    print(inventory)
elif choice == "2":
    # Code for choice 2
    slime2_defeated = True
elif choice == "3":
    # Code for choice 3
    print(f"Health : {player_health}")
    print(f"Gold : {gold}")
    print(f"Weapon : {weapon} ")
else:
    print("Invalid choice. Please enter 1, 2, or 3.")
