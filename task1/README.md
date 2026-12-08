# Hangman Game

A simple text-based Hangman game written in Python. The player guesses a hidden word one letter at a time in the console.

## Features

- Picks a random word from a list of 5 predefined words
- Allows up to 6 incorrect guesses
- Shows the word with blanks for letters not yet guessed
- Displays the letters already guessed and the incorrect guesses left
- Validates input (single letters only) and warns about repeated letters
- Plain console input and output, with no graphics or audio

## Requirements

- Python 3.6 or later
- No external libraries (uses only the built-in `random` module)

## How to Run

1. Save the code as `hangman_task1.py`.
2. Open a terminal in the same folder.
3. Run:

   ```
   python hangman_task1.py
   ```

   On some systems you may need to use `python3` instead of `python`.

## How to Play

1. The game chooses a secret word and shows it as underscores, for example `_ _ _ _ _ _`.
2. Type one letter and press Enter.
3. If the letter is in the word, it is revealed in every position where it appears.
4. If it is not in the word, you lose one of your 6 incorrect guesses.
5. You win by revealing every letter. You lose when you run out of incorrect guesses, and the word is then shown.

Repeated guesses and invalid input (numbers, symbols, or more than one character) do not cost you a life.

## Example Session

```
===== HANGMAN GAME =====
Guess the word one letter at a time. You can make 6 incorrect guesses.

Word: _ _ _ _ _ _
Guessed letters: -
Incorrect guesses left: 6
Enter a letter: p
Correct!

Word: p _ _ _ _ _
Guessed letters: p
Incorrect guesses left: 6
Enter a letter: z
Incorrect!
```

## Word List

The game currently uses these words:

`python`, `elephant`, `cricket`, `monsoon`, `library`

To change them, edit the `words` list at the top of `hangman_task1.py`.

## Project Structure

```
.
├── hangman_task1.py   # The game
└── README.md          # This file
```
