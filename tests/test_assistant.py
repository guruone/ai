"""
Unit tests for the AI Assistant application.
"""

import unittest
import logging
from unittest.mock import patch, MagicMock
from ai_assistant import AIAssistant

# Suppress logging output during tests
logging.disable(logging.CRITICAL)


class TestAIAssistant(unittest.TestCase):
    """Test cases for the AIAssistant class."""

    def setUp(self):
        """Set up test fixtures."""
        # Create assistant without API key for testing
        self.assistant = AIAssistant(api_key=None)

    def test_initialization_without_api_key(self):
        """Test that assistant can be initialized without API key."""
        assistant = AIAssistant(api_key=None)
        self.assertIsNone(assistant.client)
        self.assertEqual(assistant.model, "gpt-3.5-turbo")
        self.assertEqual(len(assistant.conversation_history), 0)

    def test_initialization_with_api_key(self):
        """Test that assistant can be initialized with API key."""
        with patch('ai_assistant.assistant.OpenAI') as mock_openai:
            assistant = AIAssistant(api_key="test-key")
            self.assertIsNotNone(assistant.client)
            mock_openai.assert_called_once_with(api_key="test-key")

    def test_set_system_prompt(self):
        """Test setting custom system prompt."""
        custom_prompt = "You are a coding assistant."
        self.assistant.set_system_prompt(custom_prompt)
        self.assertEqual(self.assistant.system_prompt, custom_prompt)

    def test_mock_response_hello(self):
        """Test mock response for hello message."""
        response = self.assistant.chat("Hello")
        self.assertIn("Hello", response)

    def test_mock_response_help(self):
        """Test mock response for help message."""
        response = self.assistant.chat("I need help")
        self.assertIn("help", response.lower())

    def test_mock_response_how_are_you(self):
        """Test mock response for 'how are you' message."""
        response = self.assistant.chat("How are you?")
        self.assertIn("doing well", response.lower())

    def test_mock_response_name(self):
        """Test mock response for name question."""
        response = self.assistant.chat("What is your name?")
        self.assertIn("AI Assistant", response)

    def test_mock_response_generic(self):
        """Test mock response for generic message."""
        response = self.assistant.chat("Random message")
        self.assertIn("demo mode", response.lower())

    def test_reset_conversation(self):
        """Test resetting conversation history."""
        # Add some messages
        self.assistant.chat("Hello")
        self.assertGreater(len(self.assistant.conversation_history), 0)
        
        # Reset
        self.assistant.reset_conversation()
        self.assertEqual(len(self.assistant.conversation_history), 0)

    def test_get_conversation_history(self):
        """Test getting conversation history."""
        # Start fresh
        self.assistant.reset_conversation()
        
        # Have a conversation
        self.assistant.chat("Hello")
        history = self.assistant.get_conversation_history()
        
        # Should have at least one message
        self.assertGreater(len(history), 0)
        
        # Verify it's a copy (modifying returned history shouldn't affect original)
        original_length = len(self.assistant.conversation_history)
        history.append({"role": "test", "content": "test"})
        self.assertEqual(len(self.assistant.conversation_history), original_length)

    @patch('ai_assistant.assistant.OpenAI')
    def test_chat_with_api(self, mock_openai_class):
        """Test chat with OpenAI API."""
        # Setup mock
        mock_client = MagicMock()
        mock_openai_class.return_value = mock_client
        
        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message.content = "Test response from API"
        mock_client.chat.completions.create.return_value = mock_response
        
        # Create assistant with API key
        assistant = AIAssistant(api_key="test-key")
        
        # Send message
        response = assistant.chat("Test message")
        
        # Verify
        self.assertEqual(response, "Test response from API")
        mock_client.chat.completions.create.assert_called_once()

    @patch('ai_assistant.assistant.OpenAI')
    def test_chat_with_api_error_handling(self, mock_openai_class):
        """Test chat error handling with OpenAI API."""
        # Setup mock to raise an exception
        mock_client = MagicMock()
        mock_openai_class.return_value = mock_client
        mock_client.chat.completions.create.side_effect = Exception("API Error")
        
        # Create assistant with API key
        assistant = AIAssistant(api_key="test-key")
        
        # Send message should raise exception
        with self.assertRaises(Exception) as context:
            assistant.chat("Test message")
        
        self.assertIn("API Error", str(context.exception))

    def test_conversation_history_maintained(self):
        """Test that conversation history is maintained across messages."""
        self.assistant.reset_conversation()
        
        # Send multiple messages
        self.assistant.chat("First message")
        self.assistant.chat("Second message")
        
        # History should have both user messages and assistant responses
        history = self.assistant.get_conversation_history()
        self.assertEqual(len(history), 4)  # 2 user messages + 2 assistant responses
        
        # Verify order
        self.assertEqual(history[0]['role'], 'user')
        self.assertEqual(history[1]['role'], 'assistant')
        self.assertEqual(history[2]['role'], 'user')
        self.assertEqual(history[3]['role'], 'assistant')


class TestMockResponses(unittest.TestCase):
    """Test cases specifically for mock response logic."""

    def setUp(self):
        """Set up test fixtures."""
        self.assistant = AIAssistant(api_key=None)

    def test_case_insensitive_responses(self):
        """Test that mock responses are case-insensitive."""
        response_lower = self.assistant.chat("hello")
        response_upper = self.assistant.chat("HELLO")
        response_mixed = self.assistant.chat("HeLLo")
        
        # All should trigger the hello response
        self.assertIn("Hello", response_lower)
        self.assertIn("Hello", response_upper)
        self.assertIn("Hello", response_mixed)


if __name__ == '__main__':
    unittest.main()
