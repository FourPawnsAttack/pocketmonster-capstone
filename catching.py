"""
====================================================================
           POKÉMON MISSION 4: THE SAFARI CATCHING ENGINE
====================================================================
Implement Pokéball catch rate calculation and shake mechanics.
====================================================================
"""

import random

# Ball power multipliers:
BALL_MODIFIERS = {
    "poke-ball": 1.0,
    "great-ball": 1.5,
    "ultra-ball": 2.0
}

def attempt_catch(wild_pokemon, ball_type="poke-ball"):
    """
    Determines whether a wild Pokémon is caught when a Pokéball is thrown.
    Catch rate scales with how much HP the wild Pokémon is missing and the ball multiplier.
    Returns a tuple of: (caught: bool, shakes: int)
    where shakes is an integer between 0 and 3. A successful catch always has 3 shakes.
    """
    
    max_hp = max(1, getattr(wild_pokemon, 'max_hp', 50))
    missing_hp_percentage = (max_hp - wild_pokemon.hp) / max_hp
    base_chance= 0.30 + (0.60 * missing_hp_percentage)
    total_chance= min(0.95,base_chance * BALL_MODIFIERS.get(ball_type,1.0))
    
    roll = random.random()
    if roll < total_chance:
        return True,3
    else:
        if roll <  total_chance + 0.15:
            return False,2
        elif roll < total_chance + 0.35:
            return False,1
        else:
            return False,0

    
    pass
