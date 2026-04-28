import pytest
from ai_toolkit.models import ChatResponse, Message


def test_chat_response_str():
    r = ChatResponse(text="hello", model="gpt-4o", provider="openai")
    assert str(r) == "hello"


def test_message_fields():
    m = Message(role="user", content="hi")
    assert m.role == "user"
    assert m.content == "hi"
