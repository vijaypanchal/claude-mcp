import os

from core.claude import Claude


def test_claude_complete_uses_anthropic(monkeypatch):
    class DummyMessages:
        def create(self, **kwargs):
            assert kwargs["model"] == "claude-test"
            assert kwargs["messages"][0]["content"] == "hello"
            return type(
                "Response", (), {"content": [type("Block", (), {"text": "hi"})()]}
            )()

    class DummyAnthropic:
        def __init__(self, api_key):
            self.api_key = api_key
            self.messages = DummyMessages()

    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    monkeypatch.setenv("CLAUDE_MODEL", "claude-test")
    monkeypatch.setattr("core.claude.Anthropic", DummyAnthropic)

    claude = Claude(model="claude-test")
    assert claude.complete("hello") == "hi"
