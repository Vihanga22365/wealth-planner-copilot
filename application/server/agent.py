# =============================================================================
# agents/tell_time_agent/agent.py
# =============================================================================
# Purpose:
# This file defines the TellTimeAgent.
# - It uses LangChain ReAct agent with Gemini (via langchain-google-genai)
# - It supports streaming responses
# - It defines a simple tool: get_time_now()
# - It handles structured responses with support for multi-turn logic
# =============================================================================

# -----------------------------------------------------------------------------
# Imports
# -----------------------------------------------------------------------------

import os                                          # To access environment variables
from datetime import datetime                      # To get the current system time
from typing import Any, Literal, AsyncIterable     # Type annotations for cleaner, safer code
import logging                                     # To optionally print internal debug/info messages

from pydantic import BaseModel                     # Used to define response validation schemas
from dotenv import load_dotenv                     # To load environment variables from .env file
from .chatbot import ChatbotClient

# Load environment variables from .env file in the parent directory (application folder)
env_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(dotenv_path=env_path)

# -----------------------------------------------------------------------------
# Logging setup
# -----------------------------------------------------------------------------
logger = logging.getLogger(__name__)               # Setup logging for debugging (not actively used)

class CustomerInfoAgent:
    """Customer Information Agent."""

    def __init__(self):
        # Initialize the client with credentials from environment variables
        self.client = ChatbotClient(
            client_id=os.getenv("SALESFORCE_CLIENT_ID"),
            client_secret=os.getenv("SALESFORCE_CLIENT_SECRET"),
            instance_url=os.getenv("SALESFORCE_BASE_URL")
        )
        self.client.start_session()

    async def invoke(self, message: str) -> str:
        """Invoke the agent with a message and return the response."""
        try:
            response = self.client.send_message(message)
            return str(response)
        except Exception as e:
            logger.error(f"Error in invoke: {str(e)}")
            return f"Error: {str(e)}"

    def __del__(self):
        """Cleanup: end the session when the agent is destroyed."""
        if hasattr(self, 'client'):
            self.client.end_session()