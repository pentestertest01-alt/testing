"""Streaming response example."""

from ai_toolkit import LLMClient

client = LLMClient(provider="openai", model="gpt-4o")
for chunk in client.stream("Write a haiku about Python."):
    print(chunk, end="", flush=True)
print()
