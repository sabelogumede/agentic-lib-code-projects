# Architecture Overview

This document provides a comprehensive overview of the Agent Project's architecture, design patterns, and system components.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     User Interface                       │
│                       (main.py)                          │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│                    Agent Layer                           │
│                   (src/agent.py)                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │  - Conversation Management                       │   │
│  │  - Message History                               │   │
│  │  - LLM Interaction                               │   │
│  └─────────────────────────────────────────────────┘   │
└────────────────────┬────────────────────────────────────┘
                     │
        ┌────────────┴────────────┐
        ▼                         ▼
┌──────────────────┐    ┌──────────────────┐
│  Configuration   │    │  Utilities       │
│  (config/)       │    │  (utils/)        │
│                  │    │                  │
│  - API Client    │    │  - Tools         │
│  - Settings      │    │  - Prompts       │
│  - Constants     │    │  - Actions       │
└────────┬─────────┘    └────────┬─────────┘
         │                       │
         └───────────┬───────────┘
                     ▼
         ┌───────────────────────┐
         │   OpenAI API          │
         │   (External Service)  │
         └───────────────────────┘
```

## Design Pattern: ReAct (Reasoning + Acting)

The project implements the ReAct pattern, which combines reasoning and acting in language models.

### ReAct Loop

```
┌──────────────┐
│   Question   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│   THOUGHT    │◄────────┐
│  (Reasoning) │         │
└──────┬───────┘         │
       │                 │
       ▼                 │
┌──────────────┐         │
│    ACTION    │         │
│  (Tool Use)  │         │
└──────┬───────┘         │
       │                 │
       ▼                 │
┌──────────────┐         │
│    PAUSE     │         │
│  (Wait)      │         │
└──────┬───────┘         │
       │                 │
       ▼                 │
┌──────────────┐         │
│ OBSERVATION  │         │
│  (Result)    │─────────┘
└──────┬───────┘    Loop if needed
       │
       ▼
┌──────────────┐
│    ANSWER    │
│   (Final)    │
└──────────────┘
```

### How It Works

1. **Thought**: Agent analyzes the question and plans approach
2. **Action**: Agent selects and executes a tool/function
3. **Pause**: Execution stops, waiting for observation
4. **Observation**: Results from the action are provided
5. **Loop or Answer**: Either continue reasoning or provide final answer

## Core Components

### 1. Agent Class (`src/agent.py`)

The central component that manages conversations with the LLM.

**Responsibilities:**
- Maintain conversation history
- Execute LLM API calls
- Manage message flow
- Handle responses

**Key Methods:**
```python
class Agent:
    def __init__(system, model, temperature)  # Initialize with system prompt
    def __call__(message)                     # Process user message
    def execute()                             # Execute LLM call
```

**Message Flow:**
```
User Input → Agent.__call__() → Agent.execute() → OpenAI API
                    ↓                                  ↓
            Append to history ←──────────── Response ←┘
                    ↓
              Return result
```

### 2. Configuration Module (`config/`)

Manages all configuration, environment variables, and API initialization.

**Files:**
- `settings.py` - Core configuration and OpenAI client
- `__init__.py` - Package exports

**Key Components:**
```python
# OpenAI client (singleton)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Configuration constants
DEFAULT_MODEL = "gpt-4o"
DEFAULT_TEMPERATURE = 0
FALLBACK_MODEL = "gpt-3.5-turbo"
```

### 3. Tools Module (`utils/tools.py`)

Contains all available actions the agent can perform.

**Architecture:**
```python
# Tool function
def tool_name(params):
    """Tool implementation"""
    return result

# Registry
known_actions = {
    "tool_name": tool_name,
    # ... more tools
}
```

**Adding New Tools:**
1. Define the function
2. Add to `known_actions` dictionary
3. Update system prompt with tool description

### 4. Prompts Module (`utils/prompts.py`)

Stores system prompts and templates.

**Structure:**
```python
AGENT_SYSTEM_PROMPT = """
Instructions for the agent:
- How to think (Thought)
- How to act (Action)
- Available tools
- Expected format
""".strip()
```

## Data Flow

### Initialization Flow

```
1. Load .env file (dotenv)
   ↓
2. Initialize OpenAI client (config/settings.py)
   ↓
3. Create Agent instance (src/agent.py)
   ↓
4. Load system prompt (utils/prompts.py)
   ↓
5. Agent ready for queries
```

### Query Processing Flow

```
1. User submits query
   ↓
2. Agent receives message (Agent.__call__)
   ↓
3. Message added to history
   ↓
4. Execute LLM call (Agent.execute)
   ↓
5. LLM responds with Thought/Action
   ↓
6. If Action → Execute tool from known_actions
   ↓
7. Add Observation to conversation
   ↓
8. Loop until Answer received
   ↓
9. Return final answer to user
```

## Module Dependencies

```
main.py
  ├── src.agent (Agent)
  │   └── config.settings (client, constants)
  ├── utils.prompts (AGENT_SYSTEM_PROMPT)
  └── utils.tools (known_actions)
      └── individual tool functions
```

## Import Strategy

The project uses a clean import strategy with `__init__.py` files:

```python
# Package level imports
from config import client, DEFAULT_MODEL
from src import Agent
from utils import calculate, known_actions, AGENT_SYSTEM_PROMPT

# Direct imports when needed
from config.settings import FALLBACK_MODEL
from src.agent import Agent
from utils.tools import calculate
from utils.prompts import AGENT_SYSTEM_PROMPT
```

## Extensibility Points

### 1. Adding New Tools

**Location**: `utils/tools.py`

```python
def new_tool(params):
    """New tool implementation"""
    # Your logic here
    return result

known_actions["new_tool"] = new_tool
```

### 2. Custom Prompts

**Location**: `utils/prompts.py`

```python
CUSTOM_PROMPT = """
Your custom prompt here
""".strip()
```

### 3. Model Configuration

**Location**: `config/settings.py`

```python
# Change default model
DEFAULT_MODEL = "gpt-4o-mini"

# Add new configurations
MAX_TOKENS = 1000
TIMEOUT = 30
```

### 4. Agent Behavior

**Location**: `src/agent.py`

Extend the Agent class:
```python
class CustomAgent(Agent):
    def custom_method(self):
        # Your custom logic
        pass
```

## Error Handling

The architecture includes error handling at multiple levels:

1. **Environment Level**: `.env` file validation
2. **Configuration Level**: API key verification
3. **Agent Level**: LLM API error handling
4. **Tool Level**: Individual tool error handling

## Performance Considerations

### Conversation History

- Agent maintains full conversation history
- Consider trimming for long conversations
- Balance context vs. token limits

### API Calls

- Each Agent.execute() = 1 API call
- ReAct pattern may require multiple calls per query
- Monitor usage and costs

### Caching

- Consider implementing response caching
- Cache tool results when appropriate
- Use consistent temperatures for cacheable results

## Security

### API Key Management

- Stored in `.env` file (not in version control)
- Loaded via `python-dotenv`
- Never hardcode keys

### Tool Execution

- `calculate` uses `eval()` - be cautious with user input
- Validate inputs before tool execution
- Consider sandboxing for production use

## Testing Strategy

### Unit Tests

Test individual components:
- Agent message handling
- Tool functions
- Configuration loading

### Integration Tests

Test component interactions:
- Agent + OpenAI API
- Agent + Tools
- Complete query flow

### End-to-End Tests

Test complete scenarios:
- Full ReAct loops
- Error scenarios
- Edge cases

## Deployment Considerations

### Environment Variables

Ensure production environment has:
- `OPENAI_API_KEY` set
- Appropriate model access
- Network access to OpenAI API

### Dependencies

- Pin dependency versions in production
- Use `requirements.txt` for consistency
- Consider containerization (Docker)

### Monitoring

Monitor:
- API call frequency and costs
- Response times
- Error rates
- Token usage

## Future Enhancements

Potential improvements:

1. **Streaming Responses** - Real-time output
2. **Tool Validation** - Input sanitization
3. **Async Support** - Concurrent operations
4. **Caching Layer** - Reduce API calls
5. **Logging System** - Better observability
6. **Plugin System** - Dynamic tool loading
7. **Web Interface** - User-friendly UI
8. **Multi-Agent Support** - Agent collaboration

## Related Resources

- [ReAct Paper](https://arxiv.org/abs/2210.03629)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [Python Design Patterns](https://refactoring.guru/design-patterns/python)

---

For implementation details, see [API Reference](./api-reference.md).
