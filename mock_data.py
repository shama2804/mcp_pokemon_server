MOCK_POKEMON_DATA = {
    "pikachu": {
        "name": "Pikachu",
        "types": ["electric"],
        "stats": {
            "hp": 35,
            "attack": 55,
            "defense": 40,
            "special_attack": 50,
            "special_defense": 50,
            "speed": 90
        },
        "abilities": ["static", "lightning-rod"],
        "moves": [
            {"name": "Thunderbolt", "type": "electric", "power": 90, "category": "special"},
            {"name": "Quick Attack", "type": "normal", "power": 40, "category": "physical"},
            {"name": "Iron Tail", "type": "steel", "power": 100, "category": "physical"},
            {"name": "Thunder Wave", "type": "electric", "status_effect": "paralysis"}
        ],
        "evolution_chain": ["Pichu", "Pikachu", "Raichu"]
    },
    "charizard": {
        "name": "Charizard",
        "types": ["fire", "flying"],
        "stats": {
            "hp": 78,
            "attack": 84,
            "defense": 78,
            "special_attack": 109,
            "special_defense": 85,
            "speed": 100
        },
        "abilities": ["blaze", "solar-power"],
        "moves": [
            {"name": "Flamethrower", "type": "fire", "power": 90, "category": "special"},
            {"name": "Dragon Claw", "type": "dragon", "power": 80, "category": "physical"},
            {"name": "Air Slash", "type": "flying", "power": 75, "category": "special"},
            {"name": "Fire Spin", "type": "fire", "power": 35, "status_effect": "burn"}
        ],
        "evolution_chain": ["Charmander", "Charmeleon", "Charizard"]
    },
    "blastoise": {
        "name": "Blastoise",
        "types": ["water"],
        "stats": {
            "hp": 79,
            "attack": 83,
            "defense": 100,
            "special_attack": 85,
            "special_defense": 105,
            "speed": 78
        },
        "abilities": ["torrent", "rain-dish"],
        "moves": [
            {"name": "Hydro Pump", "type": "water", "power": 110, "category": "special"},
            {"name": "Skull Bash", "type": "normal", "power": 130, "category": "physical"},
            {"name": "Ice Beam", "type": "ice", "power": 90, "category": "special"},
            {"name": "Toxic", "type": "poison", "status_effect": "poison"}
        ],
        "evolution_chain": ["Squirtle", "Wartortle", "Blastoise"]
    },
    "venusaur": {
        "name": "Venusaur",
        "types": ["grass", "poison"],
        "stats": {
            "hp": 80,
            "attack": 82,
            "defense": 83,
            "special_attack": 100,
            "special_defense": 100,
            "speed": 80
        },
        "abilities": ["overgrow", "chlorophyll"],
        "moves": [
            {"name": "Solar Beam", "type": "grass", "power": 120, "category": "special"},
            {"name": "Sludge Bomb", "type": "poison", "power": 90, "category": "special"},
            {"name": "Earthquake", "type": "ground", "power": 100, "category": "physical"},
            {"name": "Sleep Powder", "type": "grass", "status_effect": "paralysis"}
        ],
        "evolution_chain": ["Bulbasaur", "Ivysaur", "Venusaur"]
    }
}