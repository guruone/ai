from setuptools import setup, find_packages

setup(
    name="ai-assistant",
    version="0.1.0",
    description="A simple AI assistant application",
    author="AI Developer",
    packages=find_packages(),
    install_requires=[
        "openai>=1.0.0",
        "python-dotenv>=1.0.0",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "ai-assistant=ai_assistant.main:main",
        ],
    },
)
