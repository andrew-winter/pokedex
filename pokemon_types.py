import datetime
import json
import requests

pokeapi_v2 = "https://pokeapi.co/api/v2"

# -------------------- Functions --------------------
def get_types():
    """
    Generates Pokemon types using the pokeapi.co v2.
    Docs are located here: https://pokeapi.co/docs/v2.
    """
    type_endpoint = f"{pokeapi_v2}/type"
    type_response = requests.get(type_endpoint)
    json_response = type_response.json()
    
    # Confirm that the "count" of type responses equals the number of "results".
    done_count = 0
    skip_count = 0
    real_count = json_response["count"]
    results = json_response["results"]
    
    done_count += len(results)
    skip_count += (real_count - done_count)
    print(f"Done:\t\t{done_count}\nSkip:\t\t{skip_count}")
    
    # When all results are not in the first response, check "next"
    # in the original json_response to confirm the next endpoint.
    while skip_count > 0:
        next_endpoint = json_response["next"]
        next_response = requests.get(next_endpoint)
        next_json_resp = next_response.json()
        
        # Add additional, "next_results" to the results.
        next_results = next_json_resp["results"]
        results.append(next_results)
        
        done_count += len(next_results)
        skip_count -= len(next_results)
        print(f"Done:\t\t{done_count}\nSkip:\t\t{skip_count}")

    # The true number of types is the length of results, but using zero-based
    # indexing in Python, count from 0 to the total number of types minus 1.
    n_types = range(len(results) - 1)
    names = [results[k]["name"] for k in n_types]
    urls  = [results[v]["url"] for v in n_types]
    
    # Use a dictionary comprehension to efficiently convert JSON results.
    types = {k: v for (k, v) in zip(names, urls)}
    return types

types = get_types()

def get_damage_relations(endpoint):
    """
    """
    type_response = requests.get(endpoint)
    json_response = type_response.json()
    damage_og = json_response["damage_relations"]

    #double_damage_from = [t["name"] for t in damage_og["double_damage_from"]]
    double_damage_from = damage_og["double_damage_from"]
    double_damage_to = damage_og["double_damage_to"]
    
    half_damage_from = damage_og["half_damage_from"]
    half_damage_to = damage_og["half_damage_to"]
    
    no_damage_from = damage_og["no_damage_from"]
    no_damage_to = damage_og["no_damage_to"]
    
    damage_list = [
        double_damage_from, double_damage_to,
        half_damage_from, half_damage_to,
        no_damage_from, no_damage_to]
    
    #damage_comp = [t["name"] for t in damage_list]
    #damage_comp = [t["name"] for t in double_damage_from]
    
    damage_comp = {}
    for d in damage_list:
        damage_comp
        for t in d:
            damage_comp.append(t["name"])
    
    return damage_comp

rock = types["rock"]
rock_damage = get_damage_relations(rock)
rock_damage



type_urls = [endpoint_type + str(i) for i in range(1, num_of_types + 1)]
