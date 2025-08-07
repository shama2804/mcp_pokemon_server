from mcp_sdk.mcp import tool
from utils.pokemon_data import get_pokemon_by_name
import random

@tool
def simulate_battle(args: dict) -> dict:
    """
    Simulates a Pokémon battle between two given Pokémon names.

    Args:
        args (dict): A dictionary with keys 'pokemon1' and 'pokemon2'.

    Returns:
        dict: A dictionary containing battle logs and winner.
    """
    try:
        pokemon1_name = args.get("pokemon1")
        pokemon2_name = args.get("pokemon2")

        if not pokemon1_name or not pokemon2_name:
            return {
                "status": "error",
                "error": "Both 'pokemon1' and 'pokemon2' must be provided."
            }

        pokemon1 = get_pokemon_by_name(pokemon1_name)
        pokemon2 = get_pokemon_by_name(pokemon2_name)

        if not pokemon1 or not pokemon2:
            return {
                "status": "error",
                "error": f"One or both Pokémon not found: {pokemon1_name}, {pokemon2_name}"
            }

        log = [f"Battle starts: {pokemon1_name} vs {pokemon2_name}"]

        p1_hp = pokemon1["stats"]["hp"]
        p2_hp = pokemon2["stats"]["hp"]

        turn = 0
        while p1_hp > 0 and p2_hp > 0:
            attacker = pokemon1 if turn % 2 == 0 else pokemon2
            defender = pokemon2 if turn % 2 == 0 else pokemon1
            attacker_name = pokemon1_name if turn % 2 == 0 else pokemon2_name
            defender_name = pokemon2_name if turn % 2 == 0 else pokemon1_name
            defender_hp = p2_hp if turn % 2 == 0 else p1_hp

            move = random.choice(attacker["moves"])
            move_name = move["name"]
            power = move.get("power", 0)
            damage = int((attacker["stats"]["attack"] / max(1, defender["stats"]["defense"])) * power * 0.1)
            damage = max(1, damage)

            if turn % 2 == 0:
                p2_hp -= damage
                p2_hp = max(0, p2_hp)
            else:
                p1_hp -= damage
                p1_hp = max(0, p1_hp)

            log.append(f"{attacker_name} uses {move_name}! Deals {damage} damage. {defender_name} has {p2_hp if turn % 2 == 0 else p1_hp} HP left.")
            turn += 1

        winner = pokemon1_name if p1_hp > 0 else pokemon2_name
        log.append(f"{winner} wins the battle!")

        return {
            "status": "success",
            "data": {
                "winner": winner,
                "log": log
            }
        }

    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }
