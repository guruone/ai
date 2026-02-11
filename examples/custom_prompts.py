"""
Example: Custom System Prompt

This example demonstrates using custom system prompts
to change the assistant's behavior.
"""

from ai_assistant import AIAssistant


def main():
    """Run custom system prompt example."""
    print("=" * 50)
    print("AI Assistant - Custom System Prompt Example")
    print("=" * 50)
    print()

    # Example 1: Coding Assistant
    print("Example 1: Coding Assistant")
    print("-" * 50)
    coding_assistant = AIAssistant()
    coding_assistant.set_system_prompt(
        "You are an expert programming assistant. "
        "Provide clear, concise code examples and explanations."
    )
    
    response = coding_assistant.chat("How do I reverse a string in Python?")
    print(f"User: How do I reverse a string in Python?")
    print(f"Assistant: {response}")
    print()

    # Example 2: Creative Writing Assistant
    print("Example 2: Creative Writing Assistant")
    print("-" * 50)
    creative_assistant = AIAssistant()
    creative_assistant.set_system_prompt(
        "You are a creative writing assistant. "
        "Help users with storytelling, character development, and creative ideas."
    )
    
    response = creative_assistant.chat("Give me an idea for a science fiction story")
    print(f"User: Give me an idea for a science fiction story")
    print(f"Assistant: {response}")
    print()

    # Example 3: Math Tutor
    print("Example 3: Math Tutor")
    print("-" * 50)
    math_tutor = AIAssistant()
    math_tutor.set_system_prompt(
        "You are a patient math tutor. "
        "Explain mathematical concepts clearly and provide step-by-step solutions."
    )
    
    response = math_tutor.chat("What is the Pythagorean theorem?")
    print(f"User: What is the Pythagorean theorem?")
    print(f"Assistant: {response}")
    print()

    print("=" * 50)
    print("Examples completed!")
    print("=" * 50)


if __name__ == "__main__":
    main()
