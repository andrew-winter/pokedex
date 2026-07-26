import requests
from typing import List
from typing import Dict

class Result:
    def __init__(self, status_code: int, reason: str = "", data: List[Dict] = None):
        """Store basic pieces of Response: status code, reason, and data.
        
        TODO: Be more descriptive...
        """
        self.status_code = int(status_code)
        self.reason = str(reason)
        self.data = data if data else []
    
    def __str__(self):
        return f"{self.status_code} - {self.reason}"

class Generation:
    def __init__(
        self, id: int, name: str, abilities: List[Dict], main_region: Dict,
        moves: List[Dict], names: List[Dict], pokemon_species: List[Dict],
        types: List[Dict], version_groups: List[Dict]
    ):
        """Store a grouping of Pokemon games.
        
        `GET https://pokeapi.co/api/v2/generation/{id or name}/`
        More info: https://pokeapi.co/docs/v2#generations
        """
        self.id = id
        self.name = name
        self.abilities = abilities
        self.main_region = main_region
        self.moves = moves
        self.names = names
        self.pokemon_species = pokemon_species
        self.types = types
        self.version_groups = version_groups

class Pokemon:
    def __init__(
        self, id: int, name: str,
        height: int, weight: int,
        order: int, is_default: bool, game_indices: List[Dict],
        types: List[Dict], abilities: List[Dict],
        past_types: List[Dict], past_abilities: List[Dict],
        stats: List[Dict], moves: List[Dict], sprites: List[Dict],
        #forms, species,
        **kwargs
    ):
        """Store Pokemon data.
        
        `GET https://pokeapi.co/api/v2/pokemon/{id or name}/`
        More info: https://pokeapi.co/docs/v2#pokemon
        """
        self.id = id
        self.name = name
        self.height = height
        self.weight = weight
        self.order = order
        self.is_default = is_default
        self.game_indices = game_indices
        self.types = types
        self.abilities = abilities
        self.past_types = past_types
        self.past_abilities = past_abilities
        self.stats = stats
        self.moves = moves
        self.spries = sprites
        self.__dict__.update(kwargs)
