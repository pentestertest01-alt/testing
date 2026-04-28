from dataclasses import dataclass, field


@dataclass
class Message:
    role: str
    content: str


@dataclass
class ChatResponse:
    text: str
    model: str
    provider: str
    usage: dict = field(default_factory=dict)

    def __str__(self) -> str:
        return self.text
