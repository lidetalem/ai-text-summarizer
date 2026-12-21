"""Tests for text summarization."""
from types import SimpleNamespace
import pytest
from src.summarizer import TextSummarizer

class FakeClient:
    def __init__(self, answer="Main idea in brief."):
        self.answer = answer
        self.chat = SimpleNamespace(completions=self)
    def create(self, **kwargs):
        self.kwargs = kwargs
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=self.answer))])

def test_summarize_returns_model_text():
    client = FakeClient()
    result = TextSummarizer(client=client).summarize("A source passage.", "short", "bullets")
    assert result == "Main idea in brief."
    assert "SOURCE TEXT" in client.kwargs["messages"][1]["content"]

def test_empty_text_is_rejected():
    with pytest.raises(ValueError, match="Text cannot be empty"):
        TextSummarizer(client=FakeClient()).summarize("  ")

def test_invalid_length_is_rejected():
    with pytest.raises(ValueError, match="length must be"):
        TextSummarizer(client=FakeClient()).summarize("Some text", "tiny")
