import random

words = ["apple", "banana", "orange", "grapes", "mango"]
word = random.choice(words)

guessed_letters = []
tries = 6

print("Welcome to Hangman Game!")

while tries > 0:
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("Congratulations! You guessed the word.")
        break

    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in word:
        print("Good guess!")
        guessed_letters.append(guess)
    else:
        print("Wrong guess!")
        guessed_letters.append(guess)
        tries -= 1
        print("Remaining tries:", tries)

if tries == 0:
    print("Game Over! The word was:", word)
