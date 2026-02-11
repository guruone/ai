"""
AI Assistant Core Module

This module provides the main AI assistant functionality.
"""

import os
import logging
from typing import List, Dict, Optional
from openai import OpenAI

# Set up logger
logger = logging.getLogger(__name__)


class AIAssistant:
    """
    A simple AI assistant that can have conversations.
    """

    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-3.5-turbo"):
        """
        Initialize the AI assistant.

        Args:
            api_key: OpenAI API key. If not provided, will try to read from OPENAI_API_KEY env var.
            model: The OpenAI model to use for responses.
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            # For demo purposes, we'll allow initialization without API key
            # but warn the user via logging
            logger.warning("No OpenAI API key provided. Set OPENAI_API_KEY environment variable. Running in demo mode.")
            self.client = None
        else:
            self.client = OpenAI(api_key=self.api_key)
        
        self.model = model
        self.conversation_history: List[Dict[str, str]] = []
        self.system_prompt = "You are a helpful AI assistant."

    def set_system_prompt(self, prompt: str) -> None:
        """
        Set the system prompt for the assistant.

        Args:
            prompt: The system prompt to use.
        """
        self.system_prompt = prompt

    def chat(self, message: str) -> str:
        """
        Send a message to the AI assistant and get a response.

        Args:
            message: The user's message.

        Returns:
            The assistant's response.
        """
        # Add user message to conversation history
        self.conversation_history.append({
            "role": "user",
            "content": message
        })

        if not self.client:
            # Return a simple mock response if no API key is available
            response = self._get_mock_response(message)
            self.conversation_history.append({
                "role": "assistant",
                "content": response
            })
            return response

        # Prepare messages for the API call
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.conversation_history)

        try:
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages
            )

            assistant_message = response.choices[0].message.content

            # Add assistant response to conversation history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })

            return assistant_message

        except Exception as e:
            error_message = f"Error communicating with AI: {str(e)}"
            logger.error(error_message)
            # Re-raise the exception so the caller can handle it
            raise

    def _get_mock_response(self, message: str) -> str:
        """
        Generate a mock response when API is not available.

        Args:
            message: The user's message.

        Returns:
            A mock response.
        """
        message_lower = message.lower()
        
        if "hello" in message_lower or "hi" in message_lower:
            return "Hello! I'm an AI assistant. How can I help you today?"
        elif "how are you" in message_lower:
            return "I'm doing well, thank you for asking! How can I assist you?"
        elif "what" in message_lower and "name" in message_lower:
            return "I'm an AI Assistant, a simple conversational AI helper."
        elif "help" in message_lower:
            return "I'm here to help! You can ask me questions or have a conversation. Note: For full functionality, please set up your OpenAI API key."
        else:
            return f"I received your message: '{message}'. Note: Running in demo mode without OpenAI API. Set OPENAI_API_KEY environment variable for full functionality."

    def reset_conversation(self) -> None:
        """
        Reset the conversation history.
        """
        self.conversation_history = []

    def get_conversation_history(self) -> List[Dict[str, str]]:
        """
        Get the conversation history.

        Returns:
            List of conversation messages.
        """
        return self.conversation_history.copy()
