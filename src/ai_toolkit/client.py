from __future__ import annotations

import os
from typing import Iterator

from .models import ChatResponse, Message
from .providers import get_provider


class LLMClient:
    """Unified client for multiple LLM providers."""

    def __init__(
        self,
        provider: str = "openai",
        model: str | None = None,
        api_key: str | None = None,
        base_url: str | None = None,
        timeout: float = 60.0,
    ) -> None:
        self._provider = get_provider(
            name=provider,
            model=model,
            api_key=api_key or os.environ.get(f"{provider.upper()}_API_KEY"),
            base_url=base_url,
            timeout=timeout,
        )

    def chat(self, prompt: str, **kwargs) -> ChatResponse:
        return self._provider.chat(prompt, **kwargs)

    def stream(self, prompt: str, **kwargs) -> Iterator[str]:
        return self._provider.stream(prompt, **kwargs)

    async def achat(self, prompt: str, **kwargs) -> ChatResponse:
        return await self._provider.achat(prompt, **kwargs)
