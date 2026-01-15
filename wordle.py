import random

# List of valid 5-letter words
word_list = ["apple", "grape", "mango", "peach", "berry"]

# Randomly select the secret word
secret_word = random.choice(word_list)

MAX_ATTEMPTS = 6

print("WORDLE GAME (Python Mini Project)")
print("Guess the 5-letter word.")
print("You have 6 attempts.\n")

# Game loop
for attempt in range(1, MAX_ATTEMPTS + 1):
    guess = input(f"Attempt {attempt}: ").lower()

    # Validate input length
    if len(guess) != 5:
        print("❗ Please enter a valid 5-letter word.\n")
        continue

    feedback = []

    # Compare each letter
    for i in range(5):
        if guess[i] == secret_word[i]:
            feedback.append("🟩")  # Correct letter & position
        elif guess[i] in secret_word:
            feedback.append("🟨")  # Correct letter, wrong position
        else:
            feedback.append("⬜")  # Incorrect letter

    print("Feedback:", " ".join(feedback), "\n")

    # Check win condition
    if guess == secret_word:
        print("🎉 Congratulations! You guessed the word correctly.")
        break
else:
    print("❌ Game Over!")
    print("The correct word was:", secret_word)
