"""
projekt_2.py: druhý projekt do Engeto Online Python Akademie

author: Kristina Valterová
email: justt.cattiwo@gmail.com
discord: justt.cattiwo
"""

import random
import time

def generate_secret_number():
    digits = list("123456789")
    first_digit = random.choice(digits)

    remaining_digits = list("0123456789")
    remaining_digits.remove(first_digit)
    random.shuffle(remaining_digits)

    secret = first_digit + "".join(remaining_digits[:3])
    return secret

def validate_input(user_input):
    if not user_input.isdigit():
        return False,
    if len(user_input) != 4:
        return False,
    if user_input[0] == '0':
        return False,
    if len(set(user_input)) != 4:
        return False,
    return True, ""

def evaluate_guess(secret, guess):
    bulls = 0
    cows = 0
    for i in range(4):
        if guess[i] == secret[i]:
            bulls += 1
        elif guess[i] in secret:
            cows += 1
    return bulls, cows

def get_label(count, singular, plural):
    return singular if count == 1 else plural

def play_game():
    print("Hi there!")
    print("-" * 47)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print("-" * 47)

    secret_number = generate_secret_number()
    attempts = 0
    start_time = time.time()

    while True:
        user_guess = input("Enter a number: \n" + "-" * 47 + "\n>>> ")
        attempts += 1

        is_valid, message = validate_input(user_guess)
        if not is_valid:
            print(message)
            continue

        bulls, cows = evaluate_guess(secret_number, user_guess)

        if bulls == 4:
            end_time = time.time()
            duration = round(end_time - start_time, 1)

            print(f"Correct, you've guessed the right number\nin {attempts} guesses!")
            print("-" * 47)

            if attempts <= 5:
                rating = "amazing"
            elif attempts <= 10:
                rating = "average"
            else:
                rating = "not so good"

            print(f"That's {rating}. Total time: {duration} seconds.")
            break
        else:
            b_label = get_label(bulls, "bull", "bulls")
            c_label = get_label(cows, "cow", "cows")
            print(f"{bulls} {b_label}, {cows} {c_label}")
            print("-" * 47)

if __name__ == "__main__":
    play_game()