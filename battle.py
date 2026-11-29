"""
====================================================================
           POKÉMON MISSION 3: THE BATTLE ARENA ENGINE
====================================================================
Implement combat math, type effectiveness, and enemy AI.
====================================================================
"""

import random
from shutil import move
from poke_type import PokeType
from pokemon_data import MOVES, TYPE_CHART

def get_type_multiplier(move_type, defender_type):
    """
    Returns the damage multiplier based on elemental type matchups.
    Returns 2.0 for super effective, 0.5 for not very effective, and 1.0 for neutral.
    """
    return PokeType.get(move_type).effectiveness_against(defender_type)


def calculate_damage(move_name, attacker, defender):
    """
    Calculates the damage dealt when an attacker uses move_name on a defender.
    Considers move base power, attacker attack, defender defense, a 10% critical hit chance,
    and type effectiveness. Minimum damage dealt is 1.
    Returns a tuple of: (damage: int, is_critical: bool, type_multiplier: float)
    """
    
    if move_name not in MOVES:
        move_name = "Tackle"

    if defender.defense <= 0:
        defender.defense = 1
    move_data = MOVES[move_name]
    power = move_data["power"]
    move_type = move_data["type"]
    type_mult = get_type_multiplier(move_type,defender.poke_type)

    is_critical = random.random() < 0.1

    if is_critical:
        crit_mult = 1.5
    else:
        crit_mult = 1.0

    base_damage = (power * attacker.attack)/defender.defense

    total = base_damage * crit_mult * type_mult

    total = max(1, int(round(total)))
    
    return (total, is_critical, type_mult)



def choose_enemy_move(enemy_pokemon):
    """
    Selects a move for the enemy Pokémon from its available moveset.
    Returns the move name string.
    my_list = ["a","b"]
    print(len(my_list)) # 2
    
    """
    if len(enemy_pokemon.moves) == 0 :
        return "Tackle"
        
    else:
        return random.choice(enemy_pokemon.moves)
    
