"""
Main entry point for the agent application.
Based on: https://til.simonwillison.net/llms/python-react-pattern
"""
import re
from src.agent import Agent
from utils.prompts import AGENT_SYSTEM_PROMPT
from utils.tools import known_actions, average_dog_weight
from config.settings import client


# Regular expression to extract action from agent response
action_re = re.compile(r'^Action: (\w+): (.*)$')


def query(question, max_turns=5):
    """
    Query the agent with automatic action execution.

    Args:
        question: The question to ask the agent
        max_turns: Maximum number of reasoning loops (default: 5)

    Returns:
        The final answer from the agent
    """
    i = 0
    bot = Agent(system=AGENT_SYSTEM_PROMPT)
    next_prompt = question

    while i < max_turns:
        i += 1
        result = bot(next_prompt)
        print(result)

        # Look for actions in the response
        actions = [
            action_re.match(a)
            for a in result.split('\n')
            if action_re.match(a)
        ]

        if actions:
            # There is an action to run
            action, action_input = actions[0].groups()
            if action not in known_actions:
                raise Exception(f"Unknown action: {action}: {action_input}")

            print(f" -- running {action} {action_input}")
            observation = known_actions[action](action_input)
            print(f"Observation: {observation}")
            next_prompt = f"Observation: {observation}"
        else:
            # No more actions, we're done
            return result


def simple_example():
    """Simple example: single query."""
    print("=" * 60)
    print("SIMPLE EXAMPLE: Single Dog Weight Query")
    print("=" * 60)

    agent = Agent(system=AGENT_SYSTEM_PROMPT)
    result = agent("How much does a Toy Poodle weigh?")
    print(result)
    print()


def manual_observation_example():
    """Manual observation example: step-by-step."""
    print("=" * 60)
    print("MANUAL EXAMPLE: Step-by-Step Observations")
    print("=" * 60)

    agent = Agent(system=AGENT_SYSTEM_PROMPT)

    question = """I have 2 dogs, a border collie and a scottish terrier.
What is their combined weight?"""

    print(f"Question: {question}\n")

    # Step 1: Initial query
    result = agent(question)
    print(f"Agent: {result}\n")

    # Step 2: Provide Border Collie weight
    next_prompt = f"Observation: {average_dog_weight('Border Collie')}"
    print(f"User: {next_prompt}\n")
    result = agent(next_prompt)
    print(f"Agent: {result}\n")

    # Step 3: Provide Scottish Terrier weight
    next_prompt = f"Observation: {average_dog_weight('Scottish Terrier')}"
    print(f"User: {next_prompt}\n")
    result = agent(next_prompt)
    print(f"Agent: {result}\n")

    # Step 4: Provide calculation result
    next_prompt = f"Observation: {eval('37 + 20')}"
    print(f"User: {next_prompt}\n")
    result = agent(next_prompt)
    print(f"Agent: {result}\n")


def automated_query_example():
    """Automated query example with ReAct loop."""
    print("=" * 60)
    print("AUTOMATED EXAMPLE: ReAct Loop with Auto-Execution")
    print("=" * 60)

    question = """I have 2 dogs, a border collie and a scottish terrier.
What is their combined weight?"""

    print(f"Question: {question}\n")
    result = query(question)
    print(f"\n{'=' * 60}")
    print(f"FINAL ANSWER: {result}")
    print('=' * 60)


def calculation_example():
    """Example with pure calculation."""
    print("=" * 60)
    print("CALCULATION EXAMPLE: Math Problem")
    print("=" * 60)

    question = "What is (15 + 27) * 3?"
    print(f"Question: {question}\n")
    result = query(question)
    print(f"\n{'=' * 60}")
    print(f"FINAL ANSWER: {result}")
    print('=' * 60)


def main():
    """Main function to demonstrate agent usage."""
    # Test OpenAI connection
    print("Testing OpenAI connection...")
    try:
        chat_completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello world"}],
            max_tokens=20
        )
        print("✓ Connection successful!")
        print(f"Response: {chat_completion.choices[0].message.content}\n")
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        print("Please check your API key in .env file\n")
        return
    print(f"Available actions: {list(known_actions.keys())}\n")

    # Run examples
    try:
        # Example 1: Simple single query
        simple_example()

        # Example 2: Manual step-by-step
        manual_observation_example()

        # Example 3: Automated ReAct loop
        automated_query_example()

        # Example 4: Calculation
        calculation_example()

    except KeyboardInterrupt:
        print("\n\nInterrupted by user.")
    except Exception as e:
        print(f"\n\nError: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
