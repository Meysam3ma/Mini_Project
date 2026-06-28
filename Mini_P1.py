from utils import generate_random_number, get_integer_input, prompt_with_hint

MAX_ATTEMPTS = 6


def play():
    random_number = generate_random_number(1, 100)
    print(random_number)
    user_number = get_integer_input("enter you number")

    for _ in range(MAX_ATTEMPTS):
        if random_number < user_number:
            user_number = prompt_with_hint(" enter low number")
        elif random_number > user_number:
            user_number = prompt_with_hint("enter hight number")
        else:
            print(" you are winner")
            return
    print("you are loser")


if __name__ == "__main__":
    play()
