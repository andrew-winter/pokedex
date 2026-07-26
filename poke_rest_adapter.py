import requests
from json import JSONDecodeError
from typing import List
from typing import Dict
from exceptions import RestAdapterException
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
        try:
            response = requests.get(url=self.url + endpoint, params=params)
        except requests.exceptions.RequestException as e:
            # Custom exception defined in exceptions.py
            raise RestAdapterException("Request failed") from e
        
        try:
            response_data = response.json()
        except (ValueError, JSONDecodeError) as e:
            raise RestAdapterException("Bad JSON in response") from e
        
        # TODO: Make this more descriptive
        if response.ok:
            return Result(response.status_code, response.reason, data=response_data)
        raise Exception(response_data["reason"])

if __name__ == "__main__":
    rest_adapter = PokeRestAdapter()
    result = rest_adapter.get("generation/1")
    print(result)
    gen_one = Generation(**result.data)
    starters = [Pokemon(**rest_adapter.get(f"pokemon/{i}").data) for i in range(1, 10, 3)]
    print(starters[2].name.upper())
