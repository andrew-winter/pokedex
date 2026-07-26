from poke_rest_adapter import PokeRestAdapter
from exceptions import RestAdapterException
from models import *

class ThePokeApi:
    def __init__(self):
        self._rest_adapter = PokeRestAdapter(version="v2")
    
    def get_pokemon(self, id) -> Pokemon:
        """High-level endpoint abstraction to request one Pokemon's data.
        
        """
        result = self._rest_adapter.get(endpoint=f"pokemon/{id}")
        return Pokemon(**result.data)

if __name__ == "__main__":
    poke_api = ThePokeApi()
    pokemon = [poke_api.get_pokemon(id=i) for i in range(1, 152)]
