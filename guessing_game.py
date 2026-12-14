import random

def start_game():
    secret_number = random.randint(1, 20)
    attempts = 0
    print("Welcome to the Number Guessing Game!")
    print("I am thinking of a number between 1 and 20.")

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed it in {attempts} attempts.")
            break

if __name__ == "__main__":
    start_game()