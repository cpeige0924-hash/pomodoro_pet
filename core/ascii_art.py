# core/ascii_art.py
"""
ASCII art library for Pomodoro Pet.
Each animal has three growth stages: baby, teen, and adult.
"""

def get_pet_ascii(species: str, growth: int, mood: int) -> str:
    """Return ASCII art based on species, growth stage, and mood."""
    # Determine growth stage
    stage = "baby" if growth <= 3 else "teen" if growth <= 6 else "adult"

    # Eyes change slightly with mood
    eyes = {0: "x", 1: "-", 2: ".", 3: "o", 4: "O", 5: "Q"}
    e = eyes.get(mood, "o")

    ascii_art = {
        "cat": {
            "baby": f"""
 /\_/\\
( {e}.{e} )
 > ^ <
""",
            "teen": f"""
 /\_/\\
( ^.{e} )
 >   <
""",
            "adult": f"""
  /\_/\\  
 ( {e} {e} ) 
  ( - )  
  (   ) 
"""
        },

        "dog": {
            "baby": f"""
 /^ ^\\
( {e} {e} )
  v-v
""",
            "teen": f"""
 /^ ^\\
( • {e} )
  ( - )
""",
            "adult": f"""
 /^ ^\\
( {e} {e} )
  ( ᴥ )
   U U
"""
        },

        "rabbit": {
            "baby": f"""
 (\\_/)
 ( {e} {e})
 (     )
""",
            "teen": f"""
 (\\_/)
 ( {e} {e})
 c(") (")
""",
            "adult": f"""
 (\\_/)
 ( {e} {e})
 ( >💮< )
"""
        },

        "duck": {
            "baby": f"""
  __
<( {e}) 
 (   )
""",
            "teen": f"""
  __
<( {e} )__
 (_____)
""",
            "adult": f"""
  __
<( {e} )__/
 (_____ )
"""
        },
    }

    return ascii_art.get(species, {}).get(stage, "(🐾)")
