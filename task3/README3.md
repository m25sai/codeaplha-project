# Basic Chatbot

A simple rule-based chatbot written in Python. It reads what the user types in the console and replies with predefined responses.

## Features

- Responds to three predefined inputs with fixed replies
- Ignores differences in capital letters and extra spaces around the input
- Gives a default reply when it does not understand the input
- Keeps chatting in a loop until the user says `bye`

## Requirements

- Python 3.6 or later
- No external libraries

## How to Run

1. Save the code as `chatbot.py`.
2. Open a terminal in the same folder.
3. Run:

   ```
   python chatbot.py
   ```

   On some systems you may need to use `python3` instead of `python`.

## Supported Inputs

| You type       | Bot replies                  |
|----------------|------------------------------|
| `hello`        | Hi!                          |
| `how are you`  | I'm fine, thanks!            |
| `bye`          | Goodbye! (and the chat ends) |
| anything else  | Sorry, I don't understand that. |

## Example Session

```
===== BASIC CHATBOT =====
Try typing: hello, how are you, or bye

You: hello
Bot: Hi!

You: How are you
Bot: I'm fine, thanks!

You: what is your name
Bot: Sorry, I don't understand that.

You: bye
Bot: Goodbye!
```

## How It Works

- `get_reply(message)` is a function that cleans up the input (lowercase, no extra spaces) and uses `if-elif-else` to choose a reply.
- `main()` runs a `while` loop that keeps asking for input, prints the reply, and stops when the user types `bye`.

## Adding More Replies

To teach the bot something new, add another `elif` branch inside `get_reply`:

```python
elif message == "what is your name":
    return "I'm a simple chatbot."
```

## Key Concepts Used

- if-elif statements
- Functions
- Loops
- Input and output

## Project Structure

```
.
├── chatbot.py   # The chatbot
└── README.md    # This file
```
