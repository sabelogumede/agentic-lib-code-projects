"""
Agent module.
Contains the main Agent class for interacting with OpenAI API.
"""
from config.settings import client, DEFAULT_MODEL, DEFAULT_TEMPERATURE


class Agent:
    """
    Agent class that interacts with the OpenAI API.
    Maintains conversation history and executes LLM calls.
    """

    def __init__(
            self, system="", model=DEFAULT_MODEL,
            temperature=DEFAULT_TEMPERATURE
    ):
        """
        Initialize the Agent.

        Args:
            system: System prompt to set the agent's behavior
            model: The OpenAI model to use
            temperature: Temperature parameter for the LLM
        """
        self.system = system
        self.model = model
        self.temperature = temperature
        self.messages = []

        if self.system:
            self.messages.append({"role": "system", "content": system})

    def __call__(self, message):
        """
        Process a user message and return the agent's response.

        Args:
            message: The user's message

        Returns:
            The agent's response
        """
        self.messages.append({"role": "user", "content": message})
        result = self.execute()
        self.messages.append({"role": "assistant", "content": result})
        return result

    def execute(self):
        """
        Execute the current conversation with the OpenAI API.

        Returns:
            The content of the assistant's response
        """
        completion = client.chat.completions.create(
            model=self.model,
            temperature=self.temperature,
            messages=self.messages
        )
        return completion.choices[0].message.content
