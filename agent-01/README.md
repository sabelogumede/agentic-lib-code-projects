# Agent Project

A Python-based AI agent implementation using OpenAI's API with a ReAct (Reasoning + Acting) pattern.

Based on: https://til.simonwillison.net/llms/python-react-pattern

## 📚 Documentation

For detailed documentation, see the [`docs/`](./docs) folder:

- **[Getting Started Guide](./docs/getting-started.md)** - Setup and installation
- **[Architecture Overview](./docs/architecture.md)** - System design and components
- **[API Reference](./docs/api-reference.md)** - Detailed API documentation
- **[Usage Examples](./docs/examples.md)** - Code examples and use cases
- **[Contributing Guide](./docs/contributing.md)** - How to contribute
- **[Troubleshooting](./docs/troubleshooting.md)** - Common issues and solutions

## 🚀 Quick Start

```bash
# 1. Clone and navigate to project
cd agent-01

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup environment
cp .env.example .env
# Edit .env with your OPENAI_API_KEY

# 5. Run the application
python main.py
```

## 📁 Project Structure

```
agent-01/
├── config/                  # Configuration management
│   ├── __init__.py
│   └── settings.py          # API client & environment settings
├── src/                     # Core application code
│   ├── __init__.py
│   └── agent.py             # Main Agent class
├── utils/                   # Utilities and helpers
│   ├── __init__.py
│   ├── tools.py             # Available actions/tools
│   └── prompts.py           # System prompts & templates
├── docs/                    # Documentation
│   ├── getting-started.md
│   ├── architecture.md
│   ├── api-reference.md
│   ├── examples.md
│   ├── contributing.md
│   └── troubleshooting.md
├── main.py                  # Application entry point
├── base.py                  # Original implementation (legacy)
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## ✨ Features

- **ReAct Pattern**: Implements Reasoning + Acting loop for intelligent decision-making
- **Modular Architecture**: Clean separation of concerns for easy maintenance
- **Extensible Tools**: Easy to add custom actions and tools
- **OpenAI Integration**: Leverages GPT models for natural language understanding
- **Type-Safe**: Well-documented code with clear interfaces

## 🛠️ Technology Stack

- **Python 3.8+**
- **OpenAI API** - Language model integration
- **python-dotenv** - Environment variable management
- **httpx** - HTTP client for API requests

## 📖 Basic Usage

```python
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT

# Initialize agent
agent = Agent(system=AGENT_SYSTEM_PROMPT)

# Ask a question
response = agent("How much does a Border Collie weigh?")
print(response)
```

## 🔧 Available Actions

- **`calculate`**: Performs mathematical calculations
  ```python
  # Example: calculate: 4 * 7 / 3
  ```

- **`average_dog_weight`**: Returns average weight for dog breeds
  ```python
  # Example: average_dog_weight: Border Collie
  ```

## 🏗️ Architecture

The project follows a clean, modular architecture:

- **`config/`** - Configuration, settings, and API client initialization
- **`src/`** - Core application logic (Agent class)
- **`utils/`** - Utility functions, tools, and prompts
- **`docs/`** - Comprehensive documentation

For detailed architecture documentation, see [Architecture Overview](./docs/architecture.md).

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](./docs/contributing.md) for details on:

- Code style and standards
- Development workflow
- Testing requirements
- Pull request process

## 📝 License

MIT License - see LICENSE file for details

## 🔗 Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [ReAct Pattern Paper](https://arxiv.org/abs/2210.03629)
- [Original Blog Post](https://til.simonwillison.net/llms/python-react-pattern)

## 📧 Support

For issues and questions:
- Check the [Troubleshooting Guide](./docs/troubleshooting.md)
- Review [Examples](./docs/examples.md)
- Open an issue on GitHub

---

**Built with ❤️ using OpenAI's GPT models**
