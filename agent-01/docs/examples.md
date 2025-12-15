# Usage Examples

This guide provides practical examples for using the Agent Project in various scenarios.

## Table of Contents

- [Basic Examples](#basic-examples)
- [Advanced Examples](#advanced-examples)
- [ReAct Pattern Examples](#react-pattern-examples)
- [Custom Tool Examples](#custom-tool-examples)
- [Error Handling Examples](#error-handling-examples)

---

## Basic Examples

### Example 1: Simple Calculation

```python
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT

# Initialize agent
agent = Agent(system=AGENT_SYSTEM_PROMPT)

# Ask for a calculation
response = agent("What is 42 * 17?")
print(response)
```

**Expected Output:**
```
Thought: I need to calculate 42 * 17
Action: calculate: 42 * 17
PAUSE

[Internal: calculation returns 714]

Answer: 42 * 17 equals 714
```

### Example 2: Dog Weight Query

```python
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT

agent = Agent(system=AGENT_SYSTEM_PROMPT)

# Ask about dog weight
response = agent("How much does a Scottish Terrier weigh?")
print(response)
```

**Expected Output:**
```
Thought: I should look up the dog's weight using average_dog_weight
Action: average_dog_weight: Scottish Terrier
PAUSE

[Internal: returns "Scottish Terriers average 20 lbs"]

Answer: Scottish Terriers average 20 lbs
```

### Example 3: Conversation History

```python
from src.agent import Agent

agent = Agent(system="You are a helpful assistant.")

# Multiple exchanges
agent("My name is Alice.")
agent("What's the weather like?")
response = agent("What did I tell you my name was?")

print(response)  # Should remember: "You told me your name is Alice."
```

---

## Advanced Examples

### Example 4: Custom Temperature for Creativity

```python
from src.agent import Agent

# Creative writing with high temperature
creative_agent = Agent(
    system="You are a creative story writer.",
    temperature=0.9
)

response = creative_agent("Write a short story about a robot learning to paint.")
print(response)

# Factual responses with low temperature
factual_agent = Agent(
    system="You are a factual assistant.",
    temperature=0
)

response = factual_agent("What is the capital of Japan?")
print(response)
```

### Example 5: Multi-Step Problem Solving

```python
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT

agent = Agent(system=AGENT_SYSTEM_PROMPT)

# Complex problem requiring multiple calculations
question = """
I have 5 Border Collies. Each weighs 37 lbs and eats 2.5% of their body weight 
per day. How much total food do I need for all of them per day?
"""

response = agent(question)
print(response)
```

**Expected Process:**
```
Thought: First, I need to find out how much one Border Collie weighs
Action: average_dog_weight: Border Collie
PAUSE

Observation: A Border Collie averages 37 lbs

Thought: Now I need to calculate 2.5% of 37 lbs
Action: calculate: 37 * 0.025
PAUSE

Observation: 0.925

Thought: Now multiply by 5 dogs
Action: calculate: 0.925 * 5
PAUSE

Observation: 4.625

Answer: You need 4.625 lbs of food per day for all 5 Border Collies.
```

### Example 6: Model Comparison

```python
from src.agent import Agent

# Same question to different models
question = "Explain quantum computing in simple terms."

# GPT-4o (more capable)
agent_gpt4 = Agent(system="You are a teacher.", model="gpt-4o")
response_gpt4 = agent_gpt4(question)

# GPT-3.5-turbo (faster, cheaper)
agent_gpt35 = Agent(system="You are a teacher.", model="gpt-3.5-turbo")
response_gpt35 = agent_gpt35(question)

print("GPT-4o response:", response_gpt4)
print("\nGPT-3.5 response:", response_gpt35)
```

---

## ReAct Pattern Examples

### Example 7: Explicit ReAct Loop

```python
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT
from utils.tools import known_actions
import re

agent = Agent(system=AGENT_SYSTEM_PROMPT)

def query_with_tools(agent, question, max_iterations=5):
    """
    Process a query with explicit tool execution.
    """
    next_prompt = question
    iterations = 0
    
    while iterations < max_iterations:
        iterations += 1
        result = agent(next_prompt)
        print(f"\n--- Iteration {iterations} ---")
        print(result)
        
        # Check if we have an answer
        if "Answer:" in result:
            # Extract and return the answer
            answer = result.split("Answer:")[-1].strip()
            return answer
        
        # Look for action
        action_match = re.search(r'Action: (\w+): (.+)', result)
        if action_match:
            action_name = action_match.group(1)
            action_input = action_match.group(2)
            
            # Execute the action
            if action_name in known_actions:
                observation = known_actions[action_name](action_input)
                next_prompt = f"Observation: {observation}"
            else:
                next_prompt = f"Observation: Unknown action '{action_name}'"
        else:
            # No action found, ask agent to continue
            next_prompt = "Please continue with a Thought and Action, or provide an Answer."
    
    return "Max iterations reached without answer."

# Use it
question = "What is 15 * 8 plus the average weight of a Toy Poodle in lbs?"
answer = query_with_tools(agent, question)
print(f"\n=== Final Answer ===\n{answer}")
```

### Example 8: Custom Action in ReAct Loop

```python
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT
from utils.tools import known_actions

# Add a custom action
def get_current_year():
    """Returns the current year."""
    return "2025"

known_actions["current_year"] = get_current_year

# Update system prompt
custom_prompt = AGENT_SYSTEM_PROMPT + """

current_year:
e.g. current_year:
Returns the current year
"""

agent = Agent(system=custom_prompt)
response = agent("What year is it?")
print(response)
```

---

## Custom Tool Examples

### Example 9: Adding a Weather Tool

```python
# In utils/tools.py, add:

def get_weather(city):
    """
    Mock weather tool (in production, call real API).
    """
    weather_data = {
        "London": "Rainy, 15°C",
        "Paris": "Sunny, 22°C",
        "Tokyo": "Cloudy, 18°C",
    }
    return weather_data.get(city, f"Weather data not available for {city}")

# Register it
known_actions["weather"] = get_weather

# Update prompt
WEATHER_PROMPT = """
You run in a loop of Thought, Action, PAUSE, Observation.

Your available actions are:

weather:
e.g. weather: London
Returns current weather for a city

Example session:
Question: What's the weather in Paris?
Thought: I should check the weather using the weather action
Action: weather: Paris
PAUSE
""".strip()

# Use it
from src.agent import Agent

agent = Agent(system=WEATHER_PROMPT)
response = agent("What's the weather in Tokyo?")
print(response)
```

### Example 10: Adding a Database Tool

```python
# Mock database tool
def query_database(query):
    """
    Mock database queries.
    """
    db = {
        "total_users": 1543,
        "active_users": 892,
        "total_sales": 45230.50
    }
    
    query_lower = query.lower()
    if "users" in query_lower and "total" in query_lower:
        return f"Total users: {db['total_users']}"
    elif "users" in query_lower and "active" in query_lower:
        return f"Active users: {db['active_users']}"
    elif "sales" in query_lower:
        return f"Total sales: ${db['total_sales']}"
    else:
        return "Query not recognized"

# Register and use
from utils.tools import known_actions
known_actions["database"] = query_database

from src.agent import Agent

DB_PROMPT = """
Available actions:
database:
e.g. database: total users
Queries the database for information
""".strip()

agent = Agent(system=DB_PROMPT)
response = agent("How many active users do we have?")
print(response)
```

---

## Error Handling Examples

### Example 11: Handling API Errors

```python
from src.agent import Agent
from openai import OpenAIError, AuthenticationError, RateLimitError
import time

def robust_query(agent, question, max_retries=3):
    """
    Query with retry logic for API errors.
    """
    for attempt in range(max_retries):
        try:
            return agent(question)
        
        except AuthenticationError:
            print("Authentication failed. Check your API key.")
            return None
        
        except RateLimitError:
            wait_time = 2 ** attempt  # Exponential backoff
            print(f"Rate limited. Waiting {wait_time} seconds...")
            time.sleep(wait_time)
        
        except OpenAIError as e:
            print(f"OpenAI API error: {e}")
            if attempt < max_retries - 1:
                print(f"Retrying... (attempt {attempt + 2}/{max_retries})")
            else:
                print("Max retries reached.")
                return None
    
    return None

# Use it
agent = Agent(system="You are helpful.")
response = robust_query(agent, "What is AI?")
if response:
    print(response)
```

### Example 12: Safe Tool Execution

```python
from utils.tools import calculate

def safe_calculate(expression):
    """
    Safely execute calculations with validation.
    """
    # Whitelist allowed characters
    allowed_chars = set("0123456789+-*/.()\n ")
    
    if not all(c in allowed_chars for c in expression):
        return "Error: Invalid characters in expression"
    
    # Limit expression length
    if len(expression) > 100:
        return "Error: Expression too long"
    
    try:
        result = calculate(expression)
        return f"Result: {result}"
    except ZeroDivisionError:
        return "Error: Division by zero"
    except Exception as e:
        return f"Error: {str(e)}"

# Test it
print(safe_calculate("10 / 2"))  # Works
print(safe_calculate("10 / 0"))  # Handles error
print(safe_calculate("import os"))  # Rejected
```

### Example 13: Conversation Reset

```python
from src.agent import Agent

agent = Agent(system="You are a helpful assistant.")

# Have some conversations
agent("Remember that my favorite color is blue.")
agent("What's 2+2?")

# Check message count
print(f"Messages: {len(agent.messages)}")

# Reset conversation but keep system prompt
def reset_conversation(agent):
    """Reset agent conversation while keeping system prompt."""
    if agent.messages and agent.messages[0]["role"] == "system":
        system_message = agent.messages[0]
        agent.messages = [system_message]
    else:
        agent.messages = []

reset_conversation(agent)
print(f"Messages after reset: {len(agent.messages)}")

# Agent won't remember previous conversation
response = agent("What's my favorite color?")
print(response)  # Should say it doesn't know
```

---

## Integration Examples

### Example 14: Command-Line Interface

```python
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT

def main():
    """Simple CLI for the agent."""
    agent = Agent(system=AGENT_SYSTEM_PROMPT)
    
    print("Agent CLI - Type 'quit' to exit")
    print("-" * 40)
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not user_input:
            continue
        
        try:
            response = agent(user_input)
            print(f"\nAgent: {response}")
        except Exception as e:
            print(f"\nError: {e}")

if __name__ == "__main__":
    main()
```

### Example 15: Batch Processing

```python
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT

def batch_process(questions, output_file="results.txt"):
    """
    Process multiple questions and save results.
    """
    agent = Agent(system=AGENT_SYSTEM_PROMPT)
    
    with open(output_file, 'w') as f:
        for i, question in enumerate(questions, 1):
            print(f"Processing question {i}/{len(questions)}...")
            
            try:
                response = agent(question)
                f.write(f"Q{i}: {question}\n")
                f.write(f"A{i}: {response}\n")
                f.write("-" * 80 + "\n")
            except Exception as e:
                f.write(f"Q{i}: {question}\n")
                f.write(f"ERROR: {str(e)}\n")
                f.write("-" * 80 + "\n")
    
    print(f"Results saved to {output_file}")

# Use it
questions = [
    "What is 100 * 50?",
    "How much does a Border Collie weigh?",
    "Calculate 2 to the power of 10",
]

batch_process(questions)
```

---

## Performance Examples

### Example 16: Measuring Response Time

```python
import time
from src.agent import Agent

def benchmark_agent(questions, model="gpt-4o"):
    """
    Benchmark agent performance.
    """
    agent = Agent(system="You are helpful.", model=model)
    
    results = []
    for question in questions:
        start_time = time.time()
        response = agent(question)
        end_time = time.time()
        
        results.append({
            "question": question,
            "response_time": end_time - start_time,
            "response_length": len(response)
        })
    
    # Print statistics
    avg_time = sum(r["response_time"] for r in results) / len(results)
    print(f"\nModel: {model}")
    print(f"Average response time: {avg_time:.2f}s")
    print(f"Total questions: {len(results)}")
    
    return results

# Run benchmark
questions = [
    "What is 5 + 5?",
    "Explain photosynthesis briefly.",
    "What's the capital of France?",
]

benchmark_agent(questions, model="gpt-4o")
```

---

## See Also

- [API Reference](./api-reference.md) - Detailed API documentation
- [Architecture](./architecture.md) - System design overview
- [Troubleshooting](./troubleshooting.md) - Common issues and solutions

---

**Have a cool example?** Consider contributing! See [Contributing Guide](./contributing.md).
