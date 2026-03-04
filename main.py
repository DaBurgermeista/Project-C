from parser import parse_command as parse
from player import *
from world import rooms

# Create a player instance (for demonstration purposes)
player = Player(name="Adventurer", current_room=rooms["Tavern"])

# Core Game Loop
while True:

    # Display Room Description
    print(f"\n{player.current_room.name.capitalize()}"
          f"\n{player.current_room.description}"
          f"\n{'Exits: ' + ', '.join(player.current_room.exits.keys())}\n")

    # Handle Input
    player_input = input("> ")
    command = parse(player_input)

    try:
        if command is None:
            print("Please enter a command.\n")
        elif command.get("verb") in ["quit", "exit"]:
            break
        elif command.get("verb") in ["go", "move"]:
            # Ensure a direction is provided
            if not command.get("args"):
                print("Go where? Please specify a direction.\n")
                continue
            
            direction = command["args"][0]
            current_room = player.current_room
            # Check if the direction is a valid exit from the current room
            if direction in current_room.exits:
                # Move the player to the new room
                new_room_name = current_room.exits[direction]
                player.current_room = rooms[new_room_name]
                print(f"You move {direction} to the {new_room_name}.\n")
            else:
                print("You can't go that way.\n")
        else:
            print(f"Parsed Command: {command}\n")
    
    except Exception as e:
        print(f"An error occurred while processing the command: {e}\n")