# Provider Configuration

## OpenAI

```python
client = LLMClient(provider="openai", model="gpt-4o")
```

Set `OPENAI_API_KEY` in your environment or `.env`.

## Anthropic

```python
client = LLMClient(provider="anthropic", model="claude-3-5-sonnet-20241022")
```

Set `ANTHROPIC_API_KEY` in your environment or `.env`.

## OpenRouter

Gives access to 200+ models from a single API key.

```python
client = LLMClient(provider="openrouter", model="meta-llama/llama-3.1-70b-instruct")
```

Set `OPENROUTER_API_KEY` in your environment or `.env`.
