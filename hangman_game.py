import random

# 5 predefined words
words = ["python", "computer", "programming", "developer", "keyboard"]

# Random word selection
word = random.choice(words)

# Create hidden word
display_word = ["_"] * len(word)

# Store guessed letters
guessed_letters = []

# Maximum wrong guesses
wrong_guesses = 0
max_wrong_guesses = 6

print("🎮 Welcome to Hangman Game!")
print("You have 6 wrong guesses available.")

# Main game loop
while "_" in display_word and wrong_guesses < max_wrong_guesses:

    print("\nWord:", " ".join(display_word))
    print("Wrong guesses left:", max_wrong_guesses - wrong_guesses)

    # Take user input
    guess = input("Guess a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter only one alphabet letter!")
        continue

    # Check duplicate guess
    if guess in guessed_letters:
        print("⚠️ You already guessed this letter!")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check correct guess
    if guess in word:
        print("✅ Correct!")

        # Display correct letter
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess

    else:
        wrong_guesses += 1
        print("❌ Wrong guess!")
        print("Wrong guesses used:", wrong_guesses, "/", max_wrong_guesses)

# Final result
if "_" not in display_word:
    print("\n🎉 Congratulations! You guessed the word!")
    print("The word was:", word)
else:
    print("\n💀 Game Over!")
    print("You used all 6 wrong guesses.")
    print("The word was:", word)