
def parse_command(command_text):
    """
    Parses a command text and returns a structured representation of the command.

    Args:
        command_text (str): The raw command text input by the user.
    Returns:
        dict: A dictionary containing the verb and arguments of the command.
    """
    # Basic parsing logic (this can be expanded with more complex parsing)
    command_text = command_text.strip().lower()
    if not command_text:
        return None

    # Split the command into words
    words = command_text.split()
    verb = words[0]  # The first word is typically the verb
    args = words[1:]  # The rest are arguments

    return {
        "verb": verb,
        "args": args
    }