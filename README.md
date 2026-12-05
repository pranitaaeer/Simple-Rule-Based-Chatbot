# Simple Rule-Based Chatbot

## Project Overview

This project is a simple rule-based chatbot developed using Python. It uses predefined keywords, regular expressions, conditional statements, and intent mapping to identify user messages and generate appropriate responses.

The chatbot provides a text-based conversational experience through the terminal without using any external AI or Machine Learning models.

## Features

- Accepts user input through the terminal.
- Cleans user input by converting text to lowercase and removing unnecessary characters.
- Matches keywords using regular expressions.
- Identifies user intents using predefined patterns.
- Generates responses using predefined rules.
- Provides random responses for supported intents.
- Displays the current date and time.
- Maintains a continuous conversation until the user exits.
- Handles unknown inputs with a fallback response.

## Supported Intents

| Intent | Example User Input |
|---|---|
| Greeting | Hello, Hi, Hey |
| Goodbye | Bye, Goodbye, Exit |
| Name | What is your name? |
| Feeling | How are you? |
| Thanks | Thank you |
| Help | What can you do? |
| Time | What is the current time? |
| Date | What is today's date? |

## Technologies Used

- Python 3
- Regular Expressions (`re`)
- Random Module (`random`)
- DateTime Module (`datetime`)

## Project Structure

```text
Simple-Rule-Based-Chatbot/
│
├── chatbot.py
├── README.md
└── .gitignore
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/pranitaaeer/Simple-Rule-Based-Chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd Simple-Rule-Based-Chatbot
```

### 3. Run the Chatbot

```bash
python chatbot.py
```

No additional package installation is required because the project uses Python's built-in modules.

## Example Conversation

```text
=============================================
       WELCOME TO SIMPLE CHATBOT
=============================================

Bot: Hello! I'm your chatbot.
Bot: Type 'help' to see what I can do.
Bot: Type 'bye' to end the conversation.

You: hello
Bot: Hi there! Nice to meet you!

You: what is your name
Bot: You can call me ChatBot!

You: how are you
Bot: I'm doing great! Thanks for asking.

You: thank you
Bot: You're welcome!

You: bye
Bot: Goodbye! Have a great day!
```

## How It Works

1. **Input Processing:** Accepts messages from the user.
2. **Text Cleaning:** Converts input to lowercase and removes unnecessary characters.
3. **Pattern Matching:** Uses regular expressions to match predefined keywords.
4. **Intent Identification:** Identifies the user's intent based on matching patterns.
5. **Response Generation:** Selects an appropriate response using predefined rules.
6. **Conversation Management:** Continues the conversation until the user enters an exit keyword.

## Learning Outcomes

- Understanding rule-based chatbot development.
- Learning text preprocessing and keyword matching.
- Working with regular expressions.
- Understanding intent mapping.
- Implementing conditional logic in Python.
- Managing continuous text-based conversations.

## Future Improvements

- Add more conversational intents and responses.
- Improve keyword and pattern matching.
- Add support for a graphical user interface (GUI).
- Integrate Natural Language Processing (NLP) techniques.

## Author

Developed as part of an Artificial Intelligence Internship project.