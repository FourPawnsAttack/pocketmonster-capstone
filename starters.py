"""
====================================================================
           POKÉMON MISSION 2: PROFESSOR OAK'S STARTER LAB
====================================================================
Implement starter selection for new Pokémon trainers visiting the lab.
====================================================================
"""

from pokemon import Pokemon
from pokemon_data import STARTER_TEMPLATES

def create_starter(choice):
    """
    Creates and returns a Pokemon instance based on the player's starter choice.
    Data should be loaded from the STARTER_TEMPLATES dictionary.
    Handles case-insensitivity and unexpected inputs by defaulting to "pikachu".
    
    choice: string like 'charmander', 'squirtle', 'bulbasaur', or 'pikachu'

    """
    if not choice or not isinstance(choice,str):
        user_choice = "pikachu"
    else:
        user_choice = choice.lower().strip()
    # true or false?
    if user_choice in STARTER_TEMPLATES:
        data = STARTER_TEMPLATES[user_choice]
        new_pokemon = Pokemon(
            name = data["name"],
            poke_type = data["type"],
            max_hp= data["max_hp"],
            attack = data["attack"],
            defense = data["defense"],
            moves = list(data["moves"]),
            front_sprite = data["front_sprite"],
            back_sprite = data["back_sprite"],
        )
                              
    else:
        data = STARTER_TEMPLATES["pikachu"]
        new_pokemon = Pokemon(
        name = data["name"],
        poke_type = data["type"],
        max_hp= data["max_hp"],
        attack = data["attack"],
        defense = data["defense"],
        moves = list(data["moves"]),
        front_sprite = data["front_sprite"],
        back_sprite = data["back_sprite"],
        )

    #return Pokemon(...)
    return new_pokemon


def get_available_starters():
    """
    Returns a list of all available starter Pokémon identifiers.
    """
    return list(STARTER_TEMPLATES.keys())
