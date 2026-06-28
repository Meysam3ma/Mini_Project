import random


def get_integer_input(prompt):
    """Prompt the user until a valid integer is entered."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def play():
    """Run the number guessing game."""
    random_number = int(random.randrange(1, 100))
    user_number = get_integer_input("Enter your number: ")

    for _ in range(6):
        if random_number < user_number:
            print("Enter a lower number.")
            user_number = get_integer_input("Try again: ")
        elif random_number > user_number:
            print("Enter a higher number.")
            user_number = get_integer_input("Try again: ")
        else:
            print("You are the winner!")
            return
    print("You lost! The number was {}.".format(random_number))


if __name__ == "__main__":
    play()
