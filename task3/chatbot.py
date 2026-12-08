def get_reply(message):
    """Return a predefined reply based on the user's message."""
    message = message.strip().lower()

    if message == "hello":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."


def main():
    print("===== BASIC CHATBOT =====")
    print("Try typing: hello, how are you, or bye")

    while True:
        user_input = input("\nYou: ")
        reply = get_reply(user_input)
        print("Bot:", reply)

        if user_input.strip().lower() == "bye":
            break
main()
