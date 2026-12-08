import random


words = ["python", "elephant", "cricket", "monsoon", "library"]

MAX_WRONG = 6  

word = random.choice(words)
guessed = []   
wrong = 0

print("===== HANGMAN GAME =====")
print(f"Guess the word one letter at a time. You can make {MAX_WRONG} incorrect guesses.")

while wrong < MAX_WRONG:
    
    display = " ".join(ch if ch in guessed else "_" for ch in word)
    print("\nWord:", display)
    print("Guessed letters:", " ".join(guessed) if guessed else "-")
    print("Incorrect guesses left:", MAX_WRONG - wrong)

    if all(ch in guessed for ch in word):
        print("\nCongratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").strip().lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue
    if guess in guessed:
        print("You already guessed that letter.")
        continue

    guessed.append(guess)

    if guess in word:
        print("Correct!")
    else:
        wrong += 1
        print("Incorrect!")
else:
    
    print("\nGame over! The word was:", word)