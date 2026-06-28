import random


def get_number(prompt):
    """Prompt until a valid integer between 1 and 99 is entered."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue
        if 1 <= value <= 99:
            return value
        print("Please enter a number between 1 and 99.")


random_number = int(random.randrange(1, 100))
print(random_number)

user_number = get_number("enter your number: ")

for x in range(6):
    if random_number < user_number:
        print("enter a lower number")
        user_number = get_number("try again: ")
    elif random_number > user_number:
        print("enter a higher number")
        user_number = get_number("try again: ")
    elif random_number == user_number:
        print("you are a winner!")
        break
else:
    print("you are a loser!")
