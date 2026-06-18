# Rule-Based AI Chatbot
# Project 1 - DecodeLabs

print("=" * 50)
print("🤖 Welcome to Rule-Based AI Chatbot")
print("Type 'exit' or 'bye' to end the conversation.")
print("=" * 50)

while True:
    user_input = input("\nYou: ").lower().strip()

    # Exit conditions
    if user_input in ["exit", "bye", "quit"]:
        print("Bot: Goodbye! Have a great day. 👋")
        break

    # Greetings
    elif user_input in ["hi", "hello", "hey", "good morning", "good evening"]:
        print("Bot: Hello! How can I help you today?")

    # Asking about chatbot
    elif "your name" in user_input:
        print("Bot: I am a Rule-Based AI Chatbot.")

    # Asking about AI
    elif "what is ai" in user_input or "artificial intelligence" in user_input:
        print("Bot: Artificial Intelligence is the ability of machines to simulate human intelligence.")

    # Asking about Python
    elif "python" in user_input:
        print("Bot: Python is a popular programming language used in AI, Data Science, and Web Development.")

    # Time inquiry
    elif "how are you" in user_input:
        print("Bot: I'm doing great! Thanks for asking.")

    # Help command
    elif "help" in user_input:
        print("""
Bot: I can respond to:
- hi / hello / hey
- how are you
- what is ai
- python
- your name
- help
- exit / bye
""")

    # Thanks
    elif "thank" in user_input:
        print("Bot: You're welcome! 😊")

    # Unknown input
    else:
        print("Bot: Sorry, I don't understand that. Type 'help' to see available commands.")