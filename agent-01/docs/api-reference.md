# API Reference

Complete API documentation for the Agent Project.

## Table of Contents

- [Agent Class](#agent-class)
- [Configuration Module](#configuration-module)
- [Tools Module](#tools-module)
- [Prompts Module](#prompts-module)

---

## Agent Class

### `src.agent.Agent`

The main Agent class for interacting with OpenAI's language models.

#### Constructor

```python
Agent(system="", model=DEFAULT_MODEL, temperature=DEFAULT_TEMPERATURE)
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `system` | `str` | `""` | System prompt to guide agent behavior |
| `model` | `str` | `"gpt-4o"` | OpenAI model to use |
| `temperature` | `float` | `0` | Temperature for response generation (0-2) |

**Returns:** `Agent` instance

**Example:**

```python
from src.agent import Agent

# Basic initialization
agent = Agent()

# With system prompt
agent = Agent(system="You are a helpful assistant.")

# Custom model and temperature
agent = Agent(
    system="You are a creative writer.",
    model="gpt-4o-mini",
    temperature=0.7
)
```

#### Methods

##### `__call__(message)`

Process a user message and return the agent's response.

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `message` | `str` | User's input message |

**Returns:** `str` - Agent's response

**Example:**

```python
agent = Agent(system="You are a helpful assistant.")
response = agent("What is the capital of France?")
print(response)  # "The capital of France is Paris."
```

##### `execute()`

Execute the current conversation with the OpenAI API. Usually called internally by `__call__`.

**Returns:** `str` - Content of the assistant's response

**Example:**

```python
# Typically used internally, but can be called manually
agent = Agent()
agent.messages.append({"role": "user", "content": "Hello"})
response = agent.execute()
```

#### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `system` | `str` | System prompt |
| `model` | `str` | Model name |
| `temperature` | `float` | Temperature setting |
| `messages` | `list[dict]` | Conversation history |

**Message Format:**
```python
{
    "role": "user" | "assistant" | "system",
    "content": "message content"
}
```

---

## Configuration Module

### `config.settings`

Configuration and API client management.

#### Constants

##### `client`

OpenAI API client instance.

**Type:** `openai.OpenAI`

**Example:**

```python
from config import client

# Use directly for custom API calls
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Hello"}]
)
```

##### `DEFAULT_MODEL`

Default OpenAI model for agent operations.

**Type:** `str`  
**Value:** `"gpt-4o"`

**Example:**

```python
from config import DEFAULT_MODEL

agent = Agent(model=DEFAULT_MODEL)
```

##### `DEFAULT_TEMPERATURE`

Default temperature for response generation.

**Type:** `float`  
**Value:** `0`

**Range:** `0` (deterministic) to `2` (very creative)

**Example:**

```python
from config import DEFAULT_TEMPERATURE

# Use default (deterministic)
agent = Agent(temperature=DEFAULT_TEMPERATURE)

# Override for creative tasks
agent = Agent(temperature=0.8)
```

##### `FALLBACK_MODEL`

Fallback model for simple tasks or when primary model is unavailable.

**Type:** `str`  
**Value:** `"gpt-3.5-turbo"`

**Example:**

```python
from config import FALLBACK_MODEL

try:
    agent = Agent(model=DEFAULT_MODEL)
except Exception:
    agent = Agent(model=FALLBACK_MODEL)
```

---

## Tools Module

### `utils.tools`

Available actions and tools for the agent.

#### Functions

##### `calculate(what)`

Performs mathematical calculations.

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `what` | `str` | Mathematical expression to evaluate |

**Returns:** `float` or `int` - Calculation result

**Example:**

```python
from utils.tools import calculate

result = calculate("4 * 7 / 3")
print(result)  # 9.333333333333334

result = calculate("2 ** 10")
print(result)  # 1024
```

**⚠️ Warning:** Uses Python's `eval()`. Only use with trusted input.

##### `average_dog_weight(name)`

Returns the average weight of a dog breed.

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `name` | `str` | Dog breed name |

**Returns:** `str` - Description of average weight

**Supported Breeds:**
- Scottish Terrier
- Border Collie
- Toy Poodle
- Default (unknown breeds)

**Example:**

```python
from utils.tools import average_dog_weight

weight = average_dog_weight("Border Collie")
print(weight)  # "a Border Collies average weight is 37 lbs"

weight = average_dog_weight("Labrador")
print(weight)  # "An average dog weights 50 lbs"
```

#### Registry

##### `known_actions`

Dictionary mapping action names to their functions.

**Type:** `dict[str, callable]`

**Structure:**
```python
{
    "action_name": action_function,
    "calculate": calculate,
    "average_dog_weight": average_dog_weight
}
```

**Example:**

```python
from utils.tools import known_actions

# List available actions
print(known_actions.keys())  # dict_keys(['calculate', 'average_dog_weight'])

# Execute action dynamically
action_name = "calculate"
result = known_actions[action_name]("10 + 5")
print(result)  # 15
```

**Adding New Actions:**

```python
# In utils/tools.py

def new_action(params):
    """Your new action implementation"""
    return result

known_actions["new_action"] = new_action
```

---

## Prompts Module

### `utils.prompts`

System prompts and templates.

#### Constants

##### `AGENT_SYSTEM_PROMPT`

Main system prompt for ReAct pattern implementation.

**Type:** `str`

**Structure:**
- Instructions for Thought-Action-Pause-Observation loop
- Available actions documentation
- Example usage patterns

**Example:**

```python
from utils.prompts import AGENT_SYSTEM_PROMPT
from src.agent import Agent

# Use with agent
agent = Agent(system=AGENT_SYSTEM_PROMPT)

# View the prompt
print(AGENT_SYSTEM_PROMPT)
```

**Format:**
```
You run in a loop of Thought, Action, PAUSE, Observation.
At the end of the loop you output an Answer
...
```

**Adding Custom Prompts:**

```python
# In utils/prompts.py

CUSTOM_PROMPT = """
Your custom prompt here
- Instruction 1
- Instruction 2
""".strip()
```

---

## Complete Usage Example

### Basic Query

```python
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT

# Initialize agent
agent = Agent(system=AGENT_SYSTEM_PROMPT)

# Ask a calculation question
response = agent("What is 25 * 4?")
print(response)
```

### Multi-Step Reasoning

```python
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT

agent = Agent(system=AGENT_SYSTEM_PROMPT)

# Complex question requiring multiple steps
response = agent(
    "I have 3 Border Collies. If each eats 2% of their body weight daily, "
    "how much total food do they need per day?"
)
print(response)
```

### Custom Configuration

```python
from src.agent import Agent
from config import client

# Use custom settings
agent = Agent(
    system="You are a math tutor.",
    model="gpt-4o-mini",
    temperature=0.3
)

# Multiple queries in same conversation
agent("Explain what prime numbers are.")
agent("Is 17 prime?")
agent("What about 21?")

# Access conversation history
for msg in agent.messages:
    print(f"{msg['role']}: {msg['content']}")
```

### Direct Tool Usage

```python
from utils.tools import calculate, average_dog_weight

# Use tools directly without agent
calc_result = calculate("100 / 7")
print(f"Calculation: {calc_result}")

dog_weight = average_dog_weight("Scottish Terrier")
print(f"Dog weight: {dog_weight}")
```

### Dynamic Action Execution

```python
from utils.tools import known_actions

# Execute actions based on user input
action_name = "calculate"
action_params = "15 + 27"

if action_name in known_actions:
    result = known_actions[action_name](action_params)
    print(f"Result: {result}")
else:
    print(f"Unknown action: {action_name}")
```

---

## Type Hints

For better IDE support and type checking:

```python
from typing import List, Dict, Optional
from src.agent import Agent

def process_query(
    query: str,
    agent: Agent,
    temperature: Optional[float] = None
) -> str:
    """Process a query with optional temperature override."""
    if temperature is not None:
        agent.temperature = temperature
    return agent(query)

def get_conversation_history(agent: Agent) -> List[Dict[str, str]]:
    """Get the agent's conversation history."""
    return agent.messages
```

---

## Error Handling

### OpenAI API Errors

```python
from src.agent import Agent
from openai import OpenAIError

agent = Agent()

try:
    response = agent("Your question here")
except OpenAIError as e:
    print(f"OpenAI API error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

### Tool Errors

```python
from utils.tools import calculate

try:
    result = calculate("invalid expression")
except Exception as e:
    print(f"Calculation error: {e}")
```

---

## Best Practices

### 1. Initialize Once

```python
# ✅ Good: Initialize agent once
agent = Agent(system=AGENT_SYSTEM_PROMPT)
agent("Question 1")
agent("Question 2")

# ❌ Bad: Creating new agent for each query
Agent(system=AGENT_SYSTEM_PROMPT)("Question 1")
Agent(system=AGENT_SYSTEM_PROMPT)("Question 2")
```

### 2. Handle Long Conversations

```python
agent = Agent(system=AGENT_SYSTEM_PROMPT)

# After many exchanges, consider resetting
if len(agent.messages) > 20:
    # Keep system prompt, reset conversation
    system_msg = agent.messages[0]
    agent.messages = [system_msg]
```

### 3. Validate Tool Inputs

```python
def safe_calculate(expression: str) -> float:
    """Safely calculate with input validation."""
    # Validate expression before evaluation
    allowed_chars = set("0123456789+-*/(). ")
    if not all(c in allowed_chars for c in expression):
        raise ValueError("Invalid characters in expression")
    
    return calculate(expression)
```

---

## See Also

- [Architecture Overview](./architecture.md) - System design details
- [Examples](./examples.md) - More usage examples
- [Troubleshooting](./troubleshooting.md) - Common issues and solutions

---

**Need help?** Check the [Getting Started Guide](./getting-started.md) or [Troubleshooting](./troubleshooting.md).
