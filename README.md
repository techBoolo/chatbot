# Simple LangGraph Chatbot

This project is a simple, stateful command-line chatbot built with LangChain and LangGraph. It uses a local LLM running via Ollama to generate responses and maintains conversation history, allowing it to remember previous parts of the conversation.

## Features

- **Stateful Conversation**: Remembers previous messages for context-aware responses.
- **Local LLM**: Utilizes a local `llama3` model via Ollama, ensuring privacy and no API costs.
- **Interactive CLI**: Simple command-line interface for easy interaction.
- **Powered by LangGraph**: Demonstrates a basic implementation of a LangGraph state machine for managing conversation flow.

## Requirements

- Python 3.12+
- Ollama installed and running
- The `llama3` model pulled in Ollama (`ollama pull llama3`)
- Project dependencies (e.g., `langchain`, `langgraph`)

## Setup

1.  **Clone the repository** (if applicable) or ensure you have the project files.

2.  **Install Ollama**:
    Follow the instructions on ollama.com to download and install Ollama for your operating system.

3.  **Pull the LLM Model**:
    Open your terminal and run the following command to download the `llama3` model:
    ```sh
    ollama pull llama3
    ```

4.  **Install Python Dependencies**:
    Using `uv` (or `pip`), install the required packages from your `requirements.txt` or `uv.lock` file. Based on the project, the core dependencies are:
    ```sh
    uv pip install langchain langgraph langchain-community langchain-ollama
    ```

## Usage

1.  Make sure the Ollama application is running in the background.

2.  Run the script from your terminal:
    ```sh
    python main.py
    ```

3.  You can now start chatting with the assistant. To exit, type `quit`, `exit`, or `q`.

    **Example Session:**
    ```
    User: Hi, my name is Joe.
    Assistant: Hello Joe! How can I help you today?
    User: What is my name?
    Assistant: Your name is Joe.
    ```

## How It Works

The script in `main.py` sets up a conversational agent using LangGraph.

- **State Management**: A `State` class is defined to hold a list of messages, which acts as the conversation's memory.
- **Graph Definition**: A `StateGraph` is created with a single `chatbot` node. This node is responsible for calling the LLM.
- **LLM Integration**: The script initializes a `llama3` chat model from the local Ollama instance.
- **Interaction Loop**: The `while` loop in the script continuously prompts the user for input. Each new message is appended to a `messages` list. The entire list is then passed to the graph, which invokes the LLM with the full conversation history. The AI's response is then appended back to the `messages` list, ensuring the context is maintained for the next turn.