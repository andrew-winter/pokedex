import requests
from typing import List
from typing import Dict
from models import Result
from models import Generation
from models import Pokemon

class PokeRestAdapter:
    def __init__(self, version: str = "v2"):
        self.url = f"https://pokeapi.co/api/{version}/"
    
    def get(self, endpoint: str, params: Dict = None) -> Result:
        """Request Pokemon API endpoint (which only accepts GET requests).
        
        More info: https://pokeapi.co/docs/v2
        """
        response = requests.get(url=self.url+endpoint, params=params)
        response_data = response.json()
        if response.ok:
            return Result(response.status_code, response.reason, data=response_data)
        # TODO: Raise a custom exception
        #raise Exception(response_data["reason"])  

if __name__ == "__main__":
    pokemon_api = PokeRestAdapter()
    gen_three_result = pokemon_api.get("generation/3")
    gen_three = Generation(**gen_three_result.data)
    # First nine Pokemon
    for mon in range(1, 10):
        pokemon = Pokemon(**pokemon_api.get(f"pokemon/{mon}").data)
        print(f"id: {pokemon.id:05}\tPokémon: {pokemon.name}")
    #Pokemon(**pokemon_api.get("pokemon/1").data)
