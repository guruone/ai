"""
Example: Basic Usage

This example demonstrates basic usage of the AI Assistant.
"""

from ai_assistant import AIAssistant


def main():
    """Run basic usage example."""
    print("=" * 50)
    print("AI Assistant - Basic Usage Example")
    print("=" * 50)
    print()

    # Initialize the assistant
    print("1. Initializing AI Assistant...")
    assistant = AIAssistant()
    print("   ✓ Assistant initialized")
    print()

    # Set custom system prompt
    print("2. Setting custom system prompt...")
    assistant.set_system_prompt("You are a helpful and friendly AI assistant.")
    print("   ✓ System prompt set")
    print()

    # Have a conversation
    print("3. Having a conversation...")
    messages = [
        "Hello!",
        "What can you help me with?",
        "Tell me about yourself"
    ]

    for msg in messages:
        print(f"   User: {msg}")
        response = assistant.chat(msg)
        print(f"   Assistant: {response}")
        print()

    # Show conversation history
    print("4. Conversation history:")
    history = assistant.get_conversation_history()
    for i, msg in enumerate(history, 1):
        role = msg['role'].capitalize()
        content = msg['content'][:50] + "..." if len(msg['content']) > 50 else msg['content']
        print(f"   {i}. {role}: {content}")
    print()

    # Reset conversation
    print("5. Resetting conversation...")
    assistant.reset_conversation()
    history_after_reset = assistant.get_conversation_history()
    print(f"   ✓ Conversation reset (history length: {len(history_after_reset)})")
    print()

    print("=" * 50)
    print("Example completed successfully!")
    print("=" * 50)


if __name__ == "__main__":
    main()
