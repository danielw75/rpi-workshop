#!/usr/bin/env python3
"""
Number Guessing Game
A simple terminal game for the Raspberry Pi workshop.
"""

import random

def play_game():
    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    print("\n🎮 Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts. Good luck!\n")

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        try:
            guess = int(input(f"Attempt {attempts + 1}/{max_attempts} — Enter your guess: "))
        except ValueError:
            print("  ⚠️  Please enter a whole number.\n")
            continue

        attempts += 1

        if guess == secret:
            print(f"\n🎉 Correct! You got it in {attempts} attempt(s)!")
            break
        elif guess < secret:
            print(f"  📈 Too low! {remaining - 1} attempt(s) left.\n")
        else:
            print(f"  📉 Too high! {remaining - 1} attempt(s) left.\n")
    else:
        print(f"\n💀 Game over! The number was {secret}.")

    play_again = input("\nPlay again? (y/n): ").strip().lower()
    if play_again == 'y':
        play_game()
    else:
        print("Thanks for playing! 👋\n")

if __name__ == "__main__":
    play_game()
