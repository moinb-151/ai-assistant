# AI Assistant

A small command-line AI assistant built with Python and Google's Gemini Interactions API.

The project explores LLM tool calling, function execution, structured outputs, Pydantic validation, and multi-tool orchestration without relying on frameworks like LangChain.

## Features

- **Weather:** Retrieve current weather information for a city.
- **Calculator:** Perform arithmetic operations including addition, subtraction, multiplication, division, power, and modulo.
- **Wikipedia:** Search Wikipedia and retrieve article summaries.
- **Multiple tool calls:** Handle requests requiring multiple tools.
- **Structured validation:** Validate tool arguments and results using Pydantic.
- **Error handling:** Handle API failures, invalid results, and calculation errors.
- **Partial success:** Preserve successful tool results even when another tool fails.

## Tech Stack

- Python
- Google GenAI SDK
- Gemini Interactions API
- Pydantic
- Requests
- python-decouple
- uv

## Project Structure

```text
ai-assistant/
├── main.py
├── agent.py
├── config.py
├── tools/
│   ├── __init__.py
│   ├── calculator.py
│   ├── weather.py
│   └── wikipedia.py
├── schemas/
│   ├── __init__.py
│   └── responses.py
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-assistant.git
cd ai-assistant
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=gemini-3.1-flash-lite

WEATHER_BASE_URL=https://wttr.in
WIKIPEDIA_BASE_URL=https://en.wikipedia.org
```

You can use `.env.example` as a template.

### 4. Run the assistant

```bash
uv run main.py
```

## Example Usage

### Weather

```text
You: What's the weather in Pune?

🤖: The current weather in Pune is ...
```

### Calculator

```text
You: Calculate 25% of 840.

🤖: 210
```

### Wikipedia

```text
You: Tell me about Python.

🤖: Python is a programming language ...
```

### Multiple tools

```text
You: What's the weather in Pune and what is 25% of 840?

🤖: The weather in Pune is ...
    25% of 840 is 210.
```

## Architecture

The application follows a simple tool-calling architecture:

1. The user submits a natural-language query.
2. Gemini determines which tools are required.
3. Python executes the requested functions.
4. Pydantic validates the tool results.
5. Successful results are sent to Gemini for response generation.
6. Python handles failed tool operations and combines them with successful results when applicable.

### Tool Registry

Tools are registered explicitly in `tools/__init__.py`.

Each tool provides:

- A function declaration describing its name and parameters.
- A Python function that executes the operation.
- A Pydantic response schema for validating its output.

### Error Handling

Tool execution and response generation are handled separately.

- If all tools fail, Python returns the errors directly.
- If some tools succeed, Gemini receives only the successful results.
- If all tools succeed, the original Gemini interaction is continued with the function results.

## Learning Objectives

This project was built to understand the fundamentals of:

- LLM function calling
- Tool and function declarations
- Agent orchestration
- Dependency injection
- Pydantic validation
- Structured model outputs
- API integration and error handling
- Multi-tool execution

## Future Improvements

- Multi-round tool calling
- Automated tests for tools and agent orchestration
- Conversation history
- Additional tools
- Retrieval-Augmented Generation (RAG)

## License

MIT

```

```
