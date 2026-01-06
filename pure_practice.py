import random

coins = 0
stat_points = 0
player_stats = {
    'Health': 100,
    'Damage Points': 0
}
attacks = {
    'Punch': {
        'Damage': 20
    },
    'Slash': {
        'Damage': 40
    }
}
enemies = {
    'Normal': {
        'Health': 100,
        'Damage': 15
    },
    'Tank': {
        'Health': 150,
        'Damage': 20
    },
    'Glass Canon': {
        'Health': 80,
        'Damage': 40
    }

}
inventory = []
defensive_skills = ['Block', 'Parry', 'Heal']


def menu():
    choices = input("Welcome to the lobby. What would you like to do? SHOP|FIGHT|STATS: ")
    if choices.upper() == 'SHOP':
        shop()
    elif choices.upper() == 'STATS':
        stats()
    elif choices.upper() == 'FIGHT':
        fighting()
    else:
        print('Please try again')
        menu()

def shop():
    global inventory
    global coins
    print(f"You currently have {coins} coins.")
    print('Items:')
    print("Sword (10C)\nPotion(5C)")
    while True:
        options = input('Welcome to the shop. What would you like to buy? (Type "exit" to leave the shop) ')
        if options.lower() == 'sword':
            if coins < 10:
                print('You do not have enough to buy this sword. Come back when you have enough.')
            elif coins >= 10:
                coins -= 10
                print("Here's your sword!")
                inventory.append('sword')
        elif options.lower() == 'potion':
            if coins < 5:
                print('You do not have enough to buy this sword. Come back when you have enough.')
            elif coins >= 5:
                print("Here's your potion")
        elif options.lower() == 'exit':
            menu()

def calculate_damage(base_damage):
    damage_points = player_stats['Damage Points']
    multiplier = 1 + (damage_points * 0.05)
    return int(base_damage * multiplier)


def stats():
    global stat_points
    print(f"You currently have {stat_points} stat points. Type 'done' when you want to go back to the Menu")
    print(f"Health: {player_stats['Health']}\nDamage Points: {player_stats['Damage Points']}")
    while True:
        stat_allocation = input('Where would you like to allocate your stat points? Health or Damage: ')
        if stat_allocation.lower() == 'health':
            amount = int(input('How many of your points would you like to allocate? '))
            if amount > stat_points:
                print("Sorry, but you don't have that many stat points.")
            else:
                stat_points -= amount
                player_stats['Health'] += amount
        elif stat_allocation.lower() == 'damage':
            amount = int(input('How many of your points would you like to allocate? '))
            if amount > stat_points:
                print("Sorry, but you don't have that many stat points.")
            else:
                stat_points -= amount
                player_stats['Damage Points'] += amount
        else:
            menu()


def fighting():
    global coins, stat_points
    current_enemy = random.choice(list(enemies))
    current_enemy_stats = enemies[current_enemy]
    enemy_health = current_enemy_stats['Health']

    print(f"\nYou entered battle and you are now fighting {current_enemy}!\n")

    while player_stats['Health'] > 0 and enemy_health > 0:

        # === PLAYER TURN ===
        while True:
            used_move = input(f"Which move would you like to use? {list(attacks)}: ").lower()

            if used_move == 'punch':
                damage = 20
                enemy_health -= damage
                enemy_health = max(enemy_health, 0)
                print(f"You punched the enemy for {damage} damage!")
                print(f"Enemy has {enemy_health} health left!\n")
                break

            elif used_move == 'slash':
                if 'sword' in inventory:
                    damage = 40
                    enemy_health -= damage
                    enemy_health = max(enemy_health, 0)
                    print(f"You slashed the enemy for {damage} damage!")
                    print(f"Enemy has {enemy_health} health left!\n")
                    break
                else:
                    print("You don't have a sword. You cannot use Slash.\n")
            else:
                print("That's not a move. Please try again.\n")

        # === CHECK FOR VICTORY ===
        if enemy_health <= 0:
            print(f"You defeated the {current_enemy}!")
            coins += 3
            stat_points += 1
            print(f"You earned 3 coins and 1 stat point!")
            player_stats['Health'] = 100  # restore health after battle
            menu()
            return  # exit function cleanly

        # === ENEMY TURN ===
        player_stats['Health'] -= current_enemy_stats['Damage']
        player_stats['Health'] = max(player_stats['Health'], 0)
        print(f"The {current_enemy} attacked and dealt {current_enemy_stats['Damage']} damage!")
        print(f"You have {player_stats['Health']} health left.\n")

    # === DEFEAT HANDLING ===
    if player_stats['Health'] == 0:
        print(f"You were defeated by the {current_enemy}.")
        coins += 1
        print("You earned 1 coin for surviving.")
        player_stats['Health'] = 100
        menu()

menu()