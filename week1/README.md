# 🤖 Rule-Based AI Chatbot

A simple command-line chatbot built with Python using rule-based responses. This project demonstrates basic chatbot functionality using conditional statements and user input handling.

## 📌 Project Information

**Project:** Rule-Based AI Chatbot  
**Organization:** DecodeLabs  
**Language:** Python

## 🚀 Features

- Greets users with friendly messages
- Responds to common questions
- Provides information about:
  - Artificial Intelligence (AI)
  - Python Programming
  - Chatbot identity
- Handles help commands
- Responds to thanks
- Supports conversation termination with exit commands
- Handles unknown inputs gracefully

## 🛠️ Technologies Used

- Python 3
- Conditional Statements (`if`, `elif`, `else`)
- Loops (`while`)
- User Input Handling

## 📂 Project Structure

```text
rule_based_chatbot.py
```

## ▶️ How to Run

1. Install Python 3 if not already installed.
2. Save the code in a file named:

```text
rule_based_chatbot.py
```

3. Open a terminal or command prompt.
4. Navigate to the project directory.
5. Run the program:

```bash
python rule_based_chatbot.py
```

## 💬 Supported Commands

| User Input | Bot Response |
|------------|-------------|
| hi | Greeting |
| hello | Greeting |
| hey | Greeting |
| good morning | Greeting |
| good evening | Greeting |
| how are you | Bot status |
| what is ai | AI explanation |
| artificial intelligence | AI explanation |
| python | Python information |
| your name | Bot introduction |
| help | Show available commands |
| thank you | Welcome response |
| exit | Exit chatbot |
| bye | Exit chatbot |
| quit | Exit chatbot |

## 📖 Example Conversation

```text
==================================================
🤖 Welcome to Rule-Based AI Chatbot
Type 'exit' or 'bye' to end the conversation.
==================================================

You: hi
Bot: Hello! How can I help you today?

You: what is ai
Bot: Artificial Intelligence is the ability of machines to simulate human intelligence.

You: python
Bot: Python is a popular programming language used in AI, Data Science, and Web Development.

You: bye
Bot: Goodbye! Have a great day. 👋
```

## 🔍 How It Works

The chatbot continuously accepts user input using a `while` loop. It compares the input against predefined rules using `if-elif-else` statements and returns the corresponding response.

If the input does not match any rule, the chatbot displays:

```text
Sorry, I don't understand that. Type 'help' to see available commands.
```

## 🎯 Learning Objectives

This project helps beginners understand:

- Python syntax
- Loops and conditions
- String handling
- User interaction in terminal applications
- Basic chatbot development concepts

## 🚧 Future Improvements

- Add more conversation patterns
- Include date and time responses
- Use Natural Language Processing (NLP)
- Store conversation history
- Create a GUI version using Tkinter
- Add voice input/output support

## 👨‍💻 Author

Developed as part of the **DecodeLabs Project Series**.

## 📄 License

This project is open-source and available for educational purposes.