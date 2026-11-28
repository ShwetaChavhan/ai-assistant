# AI Assistant

A lightweight conversational AI application built using Python, LangChain, and Gradio. The application integrates with an OpenAI-compatible language model to generate contextual responses while maintaining conversation history.

## Features

- **Conversational Interface:** Interactive chat interface built with Gradio.
- **LLM Integration:** Uses LangChain and `ChatOpenAI` to communicate with language models.
- **Conversation History:** Maintains previous messages using LangChain's `HumanMessage` and `AIMessage` objects.
- **Prompt Management:** Uses `ChatPromptTemplate` and `MessagesPlaceholder` to construct prompts with conversation context.
- **Environment-based Configuration:** Loads API credentials and model configuration from environment variables.
- **Exception Handling:** Handles authentication, rate-limit, connection, timeout, and API errors.
- **Structured Logging:** Uses Python's logging module to record application events and errors.
- **Log Rotation:** Uses `RotatingFileHandler` to limit log file growth.

## Tech Stack

| Technology        | Purpose                                 |
| ----------------- | --------------------------------------- |
| Python            | Application development                 |
| LangChain         | LLM orchestration and prompt management |
| LangChain OpenAI  | Language model integration              |
| OpenAI Python SDK | API exception handling                  |
| Gradio            | Chat interface                          |
| python-dotenv     | Environment variable management         |
| Python Logging    | Application logging and error tracking  |

## Project Structure

```text
ai-assistant/
│
├── app.py
├── bot.py
├── app.log
├── logging_config.py
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
└── .env
```

### Module Responsibilities

| File                | Responsibility                                                                         |
| ------------------- | -------------------------------------------------------------------------------------- |
| `app.py`            | Application entry point, chatbot initialization, and Gradio interface.                 |
| `bot.py`            | LLM initialization, prompt construction, conversation history, and exception handling. |
| `logging_config.py` | Centralized logging configuration with console output and rotating file handler.       |
| `.env`              | Stores API credentials and model configuration.                                        |
| `requirements.txt`  | Lists project dependencies.                                                            |
| `app.log`           | Stores application logs.                                                               |

### Request Processing Flow

1. The user submits a message through the Gradio interface.
2. The application forwards the message to the `AIAssistant` instance.
3. The assistant constructs a prompt using the system instructions, conversation history, and current question.
4. LangChain invokes the configured language model.
5. The generated response is added to the conversation history.
6. The response is returned to the Gradio interface.
7. API failures and unexpected exceptions are handled and logged.

## Setup and Installation

### Prerequisites

- Python 3.10 or later.
- An API key from configured LLM provider.
- A model supported by the configured LLM provider.

### 1. Clone the Repository

```bash
git clone https://github.com/ShwetaChavhan/ai-assistant.git
cd ai-assistant
```

### 2. Create a Virtual Environment

**Windows:**

```bash
python -m venv venv
 .\venv\Scripts\Activate.ps1 
```

**Linux / macOS:**

```bash
python3 -m venv venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
OPENAI_API_KEY=<your_api_key>
OPENAI_BASE_URL="https://api.openai.com/v1"
OPENAI_MODEL=<your_model_name>
```

Replace the placeholder values with your actual API credentials and supported model name.

### 5. Run the Application

```bash
python app.py
```

Gradio will start a local web server and provide a URL to access the chatbot.

## Logging and Exception Handling

The application uses Python's built-in logging framework to capture operational events and failures.

### Logging

Logging is configured centrally in `logging_config.py`.

The application writes logs to:

- **Console:** Displays log messages during execution.
- **Log file:** Persists log messages in `app.log`.

### Exception Handling

The chatbot handles common API failures using specific exception classes:

| Exception             | Purpose                             |
| --------------------- | ----------------------------------- |
| `AuthenticationError` | Handles authentication failures.    |
| `RateLimitError`      | Handles API rate-limit errors.      |
| `APIConnectionError`  | Handles connection failures.        |
| `APITimeoutError`     | Handles API timeout errors.         |
| `APIError`            | Handles other API-related failures. |
| `Exception`           | Handles unexpected runtime errors.  |

A custom `ChatbotError` exception is used to represent chatbot-level failures and separate them from underlying API exceptions.


## Future Improvements

- Enforce input and conversation history limits.  
- Implement session-specific conversation history for multiple users.
     

## Learning Objectives

This project explores practical implementation of:

- Object-oriented programming in Python.
- LLM integration using LangChain.
- Prompt engineering and conversation context.
- Environment-based application configuration.
- Structured logging and log rotation.
- Exception handling and debugging.
- Building interactive AI applications using Gradio.

## Author

GitHub: [Shweta Chavhan](https://github.com/ShwetaChavhan)