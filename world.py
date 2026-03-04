from room import Room

# Dict to hold the rooms in the game
rooms = {
    "Tavern": Room(
        "Tavern",
        "You are in a cozy tavern, filled with the smell of ale and the sound of laughter.",
        exits={"north": "Town Square"},
    ),
    "Town Square": Room(
        "Town Square",
        "You are in the bustling town square, surrounded by shops and people.",
        exits={"south": "Tavern"},
    ),
}