# Python AI Toolkit

A lightweight Python library for building LLM-powered applications. Supports OpenAI,
Anthropic, and OpenRouter backends with a unified interface.

## Features

- Unified API for multiple LLM providers
- Built-in prompt templating and chaining
- Async support with `asyncio`
- Token usage tracking and cost estimation
- Streaming response support

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from ai_toolkit import LLMClient

client = LLMClient(provider="openai", model="gpt-4o")
response = client.chat("Explain async/await in Python in one paragraph.")
print(response.text)
```

## Providers

| Provider    | Models                          | Auth                   |
|-------------|---------------------------------|------------------------|
| OpenAI      | gpt-4o, gpt-4-turbo, gpt-3.5   | `OPENAI_API_KEY`       |
| Anthropic   | claude-3-5-sonnet, claude-3     | `ANTHROPIC_API_KEY`    |
| OpenRouter  | 200+ models                     | `OPENROUTER_API_KEY`   |

## Development Setup

```bash
git clone https://github.com/dev-tools/python-ai-toolkit.git
cd python-ai-toolkit
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

Open the project in your editor — `.vscode/settings.json` is pre-configured for
Python linting, formatting, and the recommended extensions.

## Contributing

Pull requests welcome. Please run `pytest` and `ruff check .` before submitting.

## License

MIT
