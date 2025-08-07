from mock_data import MOCK_POKEMON_DATA
from pydantic import BaseModel

def get_pokemon_data(name: str) -> dict:
    name = name.lower()
    if name in MOCK_POKEMON_DATA:
        return MOCK_POKEMON_DATA[name]
    raise ValueError(f"Pokémon '{name}' not found in database")


class MCPRequest(BaseModel):
    player_1: str
    player_2: str
    battle_type: str
