from battle_simulator import simulate_battle
from mock_data import MOCK_POKEMON_DATA

if __name__ == "__main__":
    pikachu = MOCK_POKEMON_DATA["pikachu"]
    charizard = MOCK_POKEMON_DATA["charizard"]

    battle_log, winner = simulate_battle(pikachu, charizard)

    print("\n".join(battle_log))
    print(f"\nWinner: {winner}")
