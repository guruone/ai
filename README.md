# AI Assistant

A simple yet powerful AI assistant application that provides conversational AI capabilities using OpenAI's GPT models.

## Features

- 🤖 Interactive conversational AI interface
- 💬 Maintains conversation history for context-aware responses
- 🔄 Reset conversation history when needed
- 📝 View conversation history
- 🎯 Customizable system prompts
- 🚀 Easy to use and extend

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup

1. Clone this repository:
```bash
git clone https://github.com/guruone/ai.git
cd ai
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or install the package in development mode:
```bash
pip install -e .
```

3. (Optional) Set up your OpenAI API key:

Create a `.env` file in the project root:
```bash
echo "OPENAI_API_KEY=your-api-key-here" > .env
```

Or set it as an environment variable:
```bash
export OPENAI_API_KEY=your-api-key-here
```

**Note:** The application can run in demo mode without an API key, providing mock responses for testing.

## Usage

### Interactive Mode

Run the AI assistant in interactive mode:

```bash
python -m ai_assistant.main
```

Or if installed:

```bash
ai-assistant
```

### Available Commands

- Type your message to chat with the AI
- `quit`, `exit`, or `bye` - Exit the application
- `reset` - Clear conversation history
- `history` - View conversation history

### Programmatic Usage

You can also use the AI assistant in your own Python code:

```python
from ai_assistant import AIAssistant

# Initialize the assistant
assistant = AIAssistant()

# Set a custom system prompt (optional)
assistant.set_system_prompt("You are a helpful coding assistant.")

# Chat with the assistant
response = assistant.chat("Hello, how can you help me?")
print(response)

# Get conversation history
history = assistant.get_conversation_history()

# Reset conversation
assistant.reset_conversation()
```

## Project Structure

```
ai/
├── ai_assistant/           # Main package directory
│   ├── __init__.py        # Package initialization
│   ├── assistant.py       # Core AI assistant logic
│   └── main.py           # Interactive CLI application
├── tests/                 # Test directory
│   └── test_assistant.py # Unit tests
├── .env.example          # Example environment file
├── .gitignore           # Git ignore file
├── README.md            # This file
├── requirements.txt     # Python dependencies
└── setup.py            # Package setup file
```

## Configuration

The AI assistant can be configured through:

1. **Environment Variables:**
   - `OPENAI_API_KEY` - Your OpenAI API key

2. **Code Parameters:**
   - `model` - The OpenAI model to use (default: "gpt-3.5-turbo")
   - `system_prompt` - Custom system prompt for the assistant

## Development

### Running Tests

```bash
python -m pytest tests/
```

### Code Style

This project follows PEP 8 style guidelines for Python code.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Built with OpenAI's GPT models
- Inspired by the need for simple, accessible AI assistants
