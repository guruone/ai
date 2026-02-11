"""
Main entry point for the AI Assistant application.
"""

import sys
import os
from dotenv import load_dotenv
from .assistant import AIAssistant


def main():
    """
    Main function to run the AI assistant in interactive mode.
    """
    # Load environment variables
    load_dotenv()

    print("=" * 50)
    print("AI Assistant - Interactive Mode")
    print("=" * 50)
    print()

    # Initialize the assistant
    assistant = AIAssistant()

    print("Type 'quit', 'exit', or 'bye' to end the conversation.")
    print("Type 'reset' to clear conversation history.")
    print("Type 'history' to see conversation history.")
    print()

    # Interactive loop
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()

            # Check for exit commands
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("Assistant: Goodbye! Have a great day!")
                break

            # Check for special commands
            if user_input.lower() == 'reset':
                assistant.reset_conversation()
                print("Assistant: Conversation history has been reset.")
                continue

            if user_input.lower() == 'history':
                history = assistant.get_conversation_history()
                if not history:
                    print("Assistant: No conversation history yet.")
                else:
                    print("\n--- Conversation History ---")
                    for msg in history:
                        role = msg['role'].capitalize()
                        content = msg['content']
                        print(f"{role}: {content}")
                    print("--- End of History ---\n")
                continue

            # Skip empty input
            if not user_input:
                continue

            # Get response from assistant
            response = assistant.chat(user_input)
            print(f"Assistant: {response}")
            print()

        except KeyboardInterrupt:
            print("\n\nAssistant: Goodbye! Have a great day!")
            break
        except Exception as e:
            print(f"Error: {str(e)}")
            print("Please try again.")


if __name__ == "__main__":
    main()
