import random


def generate_random_number(low=1, high=100):
    """Generate a random integer between low and high (inclusive of low, exclusive of high)."""
    return int(random.randrange(low, high))


def check_guess(random_number, user_number):
    """Compare the user's guess to the random number.

    Returns:
        'low' if the user should guess lower,
        'high' if the user should guess higher,
        'correct' if the guess is correct.
    """
    if random_number < user_number:
        return 'low'
    elif random_number > user_number:
        return 'high'
    else:
        return 'correct'


def play_game(max_attempts=6, number_range=(1, 100)):
    """Run the number guessing game interactively.

    Args:
        max_attempts: Maximum number of guesses allowed.
        number_range: Tuple of (low, high) for the random number range.

    Returns:
        True if the player wins, False otherwise.
    """
    random_number = generate_random_number(number_range[0], number_range[1])
    print(random_number)
    user_number = int(input("enter you number"))

    for x in range(max_attempts):
        result = check_guess(random_number, user_number)
        if result == 'low':
            print(" enter low number")
            user_number = int(input(" try agin"))
        elif result == 'high':
            print("enter hight number")
            user_number = int(input(" try agin"))
        elif result == 'correct':
            print(" you are winner")
            return True
    else:
        print("you are loser")
        return False


if __name__ == '__main__':
    play_game()
