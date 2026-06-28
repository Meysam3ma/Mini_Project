import random


def get_integer_input(prompt):
    """Prompt the user until a valid integer is entered."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def generate_random_number(start, end):
    """Return a random integer in [start, end)."""
    return int(random.randrange(start, end))


def prompt_with_hint(hint, retry_prompt=" try agin"):
    """Print a hint message and return the next integer input."""
    print(hint)
    return get_integer_input(retry_prompt)
