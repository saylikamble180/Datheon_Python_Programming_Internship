import random
from pathlib import Path

print("\n===== Welcome to Hangman Word Guessing Game =====")

word_file = Path(__file__).parent / "Wordfile.txt"
with open (word_file,"r") as file:
    words = file.read().splitlines()

stages = [
    # 1st incorrect guess
    """
     +---+
     |   |
     O   |
         |
         |
    =========
    """,

    # 2nd incorrect guess
    """
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,

    # 3rd incorrect guess
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,

    # 4th incorrect guess
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =========
    """,

    # 5th incorrect guess
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,

    # 6th incorrect guess
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]

secret_word = random.choice(words)
hidden_word = ["_"] * len(secret_word)
attempts = 0
max_attempts = 6
guessed_letters = set()

print("Guess the word!")
print(" ".join(hidden_word))

while attempts < max_attempts and "_" in hidden_word:

    guess = input("Enter a letter:").lower()
    

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alplabet!")
    elif guess in guessed_letters:
             print("You have already entered this letter!")
    else:
        guessed_letters.add(guess)
        if guess in secret_word:
                print("Correct guess!")
                for i in range(len(secret_word)):
                        if secret_word[i] == guess:
                            hidden_word[i] = guess
        else:
            print("Incorrect guess!")
            attempts += 1
            print(stages[attempts - 1])

    print()
    print(" ".join(hidden_word))
    print("Attempts remaining:", max_attempts - attempts)

if "_" not in hidden_word:
    print("\nCongratulation!\nYou Guessed the word correctly!")
else:
    print("Game Over! You Lost. \nThe secret word was:",secret_word)




        