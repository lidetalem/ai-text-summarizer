"""Text summarization service."""
import os
from typing import Any

from openai import OpenAI


class TextSummarizer:
    """Create concise summaries from user-provided text."""

    def __init__(self, api_key: str | None = None, model: str | None = None, client: Any | None = None):
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        if client is not None:
            self.client = client
        else:
            key = api_key or os.getenv("OPENAI_API_KEY")
            if not key:
                raise ValueError("OPENAI_API_KEY is missing. Add it to .env or pass api_key.")
            self.client = OpenAI(api_key=key)

    def summarize(self, text: str, length: str = "medium", style: str = "paragraph") -> str:
        """Summarize text with a selected length and output style."""
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Text cannot be empty.")
        if length not in {"short", "medium", "detailed"}:
            raise ValueError("length must be short, medium, or detailed.")
        if style not in {"paragraph", "bullets"}:
            raise ValueError("style must be paragraph or bullets.")

        instructions = {
            "short": "Write a very concise summary in 2-3 sentences.",
            "medium": "Write a clear summary covering the main points.",
            "detailed": "Write a structured summary that preserves important details.",
        }
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "Summarize faithfully. Do not invent facts or add claims absent from the source."},
                {"role": "user", "content": f"{instructions[length]} Use {style} format.\n\nSOURCE TEXT:\n{text.strip()}"},
            ],
        )
        result = response.choices[0].message.content
        if not isinstance(result, str) or not result.strip():
            raise RuntimeError("The model returned an empty summary.")
        return result.strip()
