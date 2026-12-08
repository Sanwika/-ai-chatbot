# AI Chatbot Using Python and Groq API

## Project Overview

This project is an AI-powered chatbot built using Python and the Groq API. It allows users to interact with a Large Language Model (LLM) through a command-line interface.

The chatbot supports real-time streaming responses, conversation history, token counting, and conversation summarization to manage longer interactions.

## Features

- **AI-Powered Conversations:** Generates responses using an LLM through the Groq API.
- **Streaming Responses:** Displays responses progressively as they are generated.
- **Conversation History:** Maintains previous messages for contextual conversations.
- **Token Counting:** Counts tokens in conversation messages using Tiktoken.
- **Conversation Summarization:** Summarizes older messages to preserve important information.
- **Sliding Window Strategy:** Retains recent messages while managing older conversation history.
- **Object-Oriented Design:** Uses Python classes and methods to organize the chatbot.

## Technologies Used

- Python
- Groq API
- Large Language Models (LLMs)
- Tiktoken
- Python-dotenv
- Pipenv

## Project Structure

```text
ai-chatbot/
│
├── chat_bot.py
├── token_count.py
├── Pipfile
├── Pipfile.lock
├── .gitignore
├── .env
└── README.md
```

> Note: `.env` contains your API key and should never be uploaded to GitHub.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sanwika/-ai-chatbot.git
```

### 2. Navigate to the project directory

```bash
cd -ai-chatbot
```

### 3. Install Pipenv

```bash
python -m pip install pipenv
```

### 4. Install project dependencies

```bash
pipenv install
```

### 5. Configure the API key

Create a `.env` file in the project directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from the [Groq Console](https://console.groq.com/).

### 6. Run the chatbot

```bash
pipenv run python chat_bot.py
```

## Usage

1. Run the chatbot using the command above.
2. Enter your questions in the terminal.
3. The chatbot generates streaming responses.
4. Type `exit` to end the conversation.

## Learning Outcomes

Through this project, I explored:

- Connecting Python applications to LLM APIs.
- Understanding LLM requests and responses.
- Working with streaming API responses.
- Managing conversation history.
- Understanding tokens and tokenization.
- Implementing conversation summarization.
- Applying Object-Oriented Programming in an AI application.

## Future Improvements

- Add a graphical user interface.
- Implement Retrieval-Augmented Generation (RAG).
- Add persistent conversation memory.
- Improve token counting and context-window management.

## Author

**Sanwika**

[GitHub Profile](https://github.com/Sanwika)
