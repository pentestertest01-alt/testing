from __future__ import annotations


def get_provider(name: str, **kwargs):
    providers = {
        "openai":     "_OpenAIProvider",
        "anthropic":  "_AnthropicProvider",
        "openrouter": "_OpenRouterProvider",
    }
    if name not in providers:
        raise ValueError(f"Unknown provider: {name!r}. Choose from {list(providers)}")
    raise NotImplementedError(f"{providers[name]} not yet imported — install extras.")
