"""Simple chatbot module."""


class ChatBot:
    """A simple rule-based chatbot."""

    def __init__(self, name="ChatBot"):
        self.name = name
        self.responses = {
            "hello": "Hello! I am {0}. How can I help you today?".format(self.name),
            "hi": "Hi there! I am {0}. What is on your mind?".format(self.name),
            "bye": "Goodbye! Have a great day!",
            "help": "I can chat with you. Try saying hello, hi, or bye!",
            "default": "I am not sure I understand. Could you rephrase that?",
        }

    def respond(self, message):
        """Return a response for the given user message."""
        key = message.lower().strip()
        return self.responses.get(key, self.responses["default"])


def main():
    """Run the chatbot in an interactive loop."""
    bot = ChatBot("CHAT-BOT")
    print("{0}: Hello! Type 'bye' to exit.".format(bot.name))

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        response = bot.respond(user_input)
        print("{0}: {1}".format(bot.name, response))
        if user_input.lower() == "bye":
            break


if __name__ == "__main__":
    main()
