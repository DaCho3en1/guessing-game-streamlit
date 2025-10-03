import random
print("Welcome to the Number Guessing Game!")

# The computer picks a secret number
secret_number = random.randint(1, 20)

# Ask the player to guess the number
attempts = 0
guess = 0

while guess != secret_number:
    guess = int(input("Guess a number between 1 and 20: "))
    attempts += 1

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"Correct! The number was, {secret_number}."  )
        print(f"Congratulations! You've guessed the number {secret_number} in {attempts} attempts.")