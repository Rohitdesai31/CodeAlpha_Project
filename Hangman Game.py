import random

# List of 5 predefined words
words = ["apple", "tiger", "phone", "water", "chair"]

# Randomly choose a word
secret_word = random.choice(words)

# Keep track of guessed letters
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

# Create display version (e.g., _ p p l e)
display_word = ["_" for _ in secret_word]

print("=== Welcome to Hangman ===")
print("Guess the word letter by letter!")

# Main game loop
while wrong_guesses < max_wrong and "_" in display_word:
    print("\nWord:", " ".join(display_word))
    print("Wrong guesses:", wrong_guesses, "/", max_wrong)

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter!")
        continue

    # Already guessed?
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check if letter is in the word
    if guess in secret_word:
        print("✔ Good guess!")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display_word[i] = guess
    else:
        print("✖ Wrong guess!")
        wrong_guesses += 1

# End of game
print("\n=== Game Over ===")
if "_" not in display_word:
    print("🎉 You Won! The word was:", secret_word)
else:
    print("😢 You Lost! The word was:", secret_word)
