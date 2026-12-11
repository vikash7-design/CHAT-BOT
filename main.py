"""Entry point for the CHAT-BOT application."""

from chatbot import ChatBot


def main():
    """Run the chatbot."""
    bot = ChatBot("CHAT-BOT")
    print("{0}: Hello! Type 'bye' to exit.".format(bot.name))

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        response = bot.respond(user_input)
        print("{0}: {1}".format(bot.name, response))

        if user_input.lower() == "bye":
            break


if __name__ == "__main__":
    main()
