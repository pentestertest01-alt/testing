"""Basic chat example using the unified LLMClient."""

from ai_toolkit import LLMClient

client = LLMClient(provider="anthropic", model="claude-3-5-sonnet-20241022")
response = client.chat("What is the capital of France?")
print(response.text)
