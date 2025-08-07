# battle_simulator.py

# Dummy damage calculator
def calculate_damage(attacker, defender, move):
    power = move.get('power', 0)
    if move.get('category') == 'physical':
        attack = attacker['stats']['attack']
        defense = defender['stats']['defense']
    elif move.get('category') == 'special':
        attack = attacker['stats']['special_attack']
        defense = defender['stats']['special_defense']
    else:
        return 0

    damage = max(1, ((2 * attack / (defense + 1)) * power) / 50 + 2)
    return int(damage)

# Simulate battle function
def simulate_battle(pokemon1: dict, pokemon2: dict):
    try:
        hp1 = pokemon1['stats']['hp']
        hp2 = pokemon2['stats']['hp']

        move1 = pokemon1['moves'][0]
        move2 = pokemon2['moves'][0]

        battle_log = []

        damage1 = calculate_damage(pokemon1, pokemon2, move1)
        hp2 -= damage1
        battle_log.append(f"{pokemon1['name']} used {move1['name']} and dealt {damage1} damage to {pokemon2['name']}")

        if hp2 > 0:
            damage2 = calculate_damage(pokemon2, pokemon1, move2)
            hp1 -= damage2
            battle_log.append(f"{pokemon2['name']} used {move2['name']} and dealt {damage2} damage to {pokemon1['name']}")
        else:
            battle_log.append(f"{pokemon2['name']} fainted!")

        if hp1 > hp2:
            winner = pokemon1['name']
        elif hp2 > hp1:
            winner = pokemon2['name']
        else:
            winner = 'Draw'

        return battle_log, winner

    except Exception as e:
        raise RuntimeError(f"Battle simulation failed: {str(e)}")
