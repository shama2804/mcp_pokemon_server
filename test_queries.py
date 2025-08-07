import requests

BASE_URL = "http://localhost:8000"

# Test Pokémon Data Resource
print("\n--- Testing Pokémon Data Resource ---")
res = requests.post(
    f"{BASE_URL}/mcp/resources/pokemon_data",
    json={
        "resource": "pokemon_data",
        "arguments": {
            "name": "Pikachu"
        }
    }
)
print(res.json())

# Test Battle Simulation Tool
print("\n--- Testing Battle Simulation Tool ---")
res = requests.post(
    f"{BASE_URL}/mcp/tools/battle_simulator",
    json={
        "tool": "battle_simulator",
        "arguments": {
            "pokemon1": "Pikachu",
            "pokemon2": "Bulbasaur",
            "battle_type": "standard"   # ✅ Added missing argument
        }
    }
)
print(res.json())
