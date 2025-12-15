"""
Configuration module for the agent project.
Handles environment variables and API client initialization.
"""
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Get API key from environment
api_key = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client with error handling
if not api_key:
    print("⚠️  Warning: OPENAI_API_KEY not found in environment variables.")
    print("   Please create a .env file with your API key:")
    print("   OPENAI_API_KEY=your-api-key-here")
    print("")
    # Initialize client without key (will fail on first API call
    # with clear error)
    client = OpenAI()
else:
    client = OpenAI(api_key=api_key)

# Configuration settings
DEFAULT_MODEL = "gpt-4o"
DEFAULT_TEMPERATURE = 0
FALLBACK_MODEL = "gpt-3.5-turbo"
