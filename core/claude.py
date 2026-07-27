import os
from typing import Optional

from anthropic import Anthropic


class Claude:
    def __init__(self, model: str, api_key: Optional[str] = None):
        self.model = model or os.getenv("CLAUDE_MODEL", "")
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY", "")
        self.client = Anthropic(api_key=self.api_key) if self.api_key else None

    def complete(self, prompt: str) -> str:
        if not self.client:
            raise RuntimeError("ANTHROPIC_API_KEY is not configured")

        response = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}],
        )

        if not response.content:
            return ""

        return "".join(
            getattr(block, "text", "")
            for block in response.content
            if getattr(block, "text", None)
        )
