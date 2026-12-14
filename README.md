# Number Guessing Game

A simple command-line Python game where the player tries to guess a randomly generated secret number between **1 and 20**.

## Features
- Generates a random target number on every run using Python's built-in `random` module.
- Gives instant feedback (`Too low!` or `Too high!`) after every guess.
- Tracks and displays the total number of attempts taken to win.

## Prerequisites
- Python 3.x installed on your system.

## How to Run
1. Clone this repository to your local machine:
   ```bash
   git clone https://github.com
   ```
2. Navigate into the project folder:
   ```bash
   cd basic
   ```
3. Run the Python script:
   ```bash
   python guessing_game.py
   ```

## Sample Output
```text
Welcome to the Number Guessing Game!
I am thinking of a number between 1 and 20.
Enter your guess: 10
Too low! Try again.
Enter your guess: 16
Too high! Try again.
Enter your guess: 14
Congratulations! You guessed it in 3 attempts.
```