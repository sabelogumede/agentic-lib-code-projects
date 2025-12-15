# Getting Started Guide

Welcome to the Agent Project! This guide will help you set up and run the project in minutes.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8 or higher**
- **pip** (Python package manager)
- **OpenAI API Key** - Get one at [OpenAI Platform](https://platform.openai.com/)

## Installation Steps

### 1. Clone or Download the Project

```bash
cd /path/to/agent-01
```

### 2. Create a Virtual Environment

Creating a virtual environment isolates your project dependencies:

**On Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt when activated.

### 3. Install Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

This will install:
- `openai>=1.0.0` - OpenAI API client
- `python-dotenv>=1.0.0` - Environment variable management
- `httpx>=0.24.0` - HTTP client library

### 4. Configure Environment Variables

Create your environment configuration file:

```bash
cp .env.example .env
```

Edit the `.env` file and add your OpenAI API key:

```bash
# .env
OPENAI_API_KEY=sk-your-actual-api-key-here
```

**⚠️ Security Note:** Never commit the `.env` file to version control. It's already in `.gitignore`.

### 5. Verify Installation

Test that everything is working:

```bash
python main.py
```

You should see output confirming the OpenAI connection and agent initialization.

## Project Configuration

### OpenAI Models

The default configuration uses:
- **Primary Model**: `gpt-4o` (for agent operations)
- **Fallback Model**: `gpt-3.5-turbo` (for simple tasks)

To change the model, edit `config/settings.py`:

```python
DEFAULT_MODEL = "gpt-4o"  # Change to your preferred model
DEFAULT_TEMPERATURE = 0   # 0 = deterministic, 1 = creative
```

### Available Models

- `gpt-4o` - Most capable, best for complex reasoning
- `gpt-4o-mini` - Faster, more cost-effective
- `gpt-3.5-turbo` - Legacy model, good for simple tasks

## First Steps

### Test the Agent

Create a simple test script:

```python
# test_agent.py
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT

# Initialize the agent
agent = Agent(system=AGENT_SYSTEM_PROMPT)

# Ask a question
result = agent("What is 15 * 23?")
print(result)
```

Run it:

```bash
python test_agent.py
```

### Understanding the Output

The agent will:
1. **Think** about the question (Thought)
2. **Choose an action** to perform (Action)
3. **Pause** for observation (PAUSE)
4. **Process** the result (Observation)
5. **Provide an answer** (Answer)

## Common Issues

### "No module named 'openai'"

**Solution**: Ensure your virtual environment is activated and dependencies are installed:
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### "OpenAI API key not found"

**Solution**: 
1. Check that `.env` file exists
2. Verify `OPENAI_API_KEY` is set correctly
3. No spaces around the `=` sign
4. No quotes needed around the key

### "Module not found" errors

**Solution**: Run Python from the project root directory:
```bash
cd /path/to/agent-01
python main.py
```

## Next Steps

Now that you have the project running:

1. **[Read the Architecture Guide](./architecture.md)** - Understand how the system works
2. **[Explore Examples](./examples.md)** - See more usage patterns
3. **[API Reference](./api-reference.md)** - Learn about available functions
4. **[Contributing Guide](./contributing.md)** - Start contributing to the project

## Development Tips

### Deactivate Virtual Environment

When done working:
```bash
deactivate
```

### Update Dependencies

To update all packages:
```bash
pip install --upgrade -r requirements.txt
```

### IDE Setup

For VS Code, install the Python extension and select your virtual environment:
1. `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
2. Type "Python: Select Interpreter"
3. Choose the interpreter from `./venv/`

## Getting Help

- **Troubleshooting**: See [Troubleshooting Guide](./troubleshooting.md)
- **API Questions**: Check [API Reference](./api-reference.md)
- **Examples**: Browse [Usage Examples](./examples.md)

Happy coding! 🚀
