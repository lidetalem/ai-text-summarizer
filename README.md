# AI Text Summarizer

A Python tool that turns long text into a shorter, readable summary using the OpenAI API. You can choose a short, medium, or detailed summary and optionally request bullet points.

## What it does

- Summarizes pasted text while keeping the main ideas
- Supports short, medium, and detailed output
- Can return a paragraph or bullet points
- Checks input before sending a request
- Keeps the API key outside the source code
- Includes tests that run without an API call

## Stack

Python 3.10+, OpenAI Python SDK, python-dotenv, pytest.

## Setup

```bash
git clone https://github.com/lidetalem/ai-text-summarizer.git
cd ai-text-summarizer
python -m venv .venv
```

Activate the environment with `.venv\Scripts\Activate.ps1` on Windows PowerShell, or `source .venv/bin/activate` on macOS/Linux.

```bash
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` (PowerShell: `Copy-Item .env.example .env`) and add your key:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

## Use from Python

```python
from dotenv import load_dotenv
from src.summarizer import TextSummarizer

load_dotenv()
summarizer = TextSummarizer()
summary = summarizer.summarize(
    "Paste a long article or set of notes here...",
    length="short",
    style="bullets",
)
print(summary)
```

Supported lengths are `short`, `medium`, and `detailed`. Supported styles are `paragraph` and `bullets`.

## Run tests

```bash
python -m pytest
```

Tests use a fake client and do not require an API key.

## Project structure

- `src/summarizer.py` — summarization logic
- `examples/basic_summary.py` — example usage
- `tests/test_summarizer.py` — unit tests
- `.env.example` — configuration template

## Notes and next steps

An OpenAI API key and internet connection are needed for real summaries. API usage may incur charges. Very large documents may need to be split into smaller sections; this starter version does not implement document chunking. Possible improvements include file upload, PDF extraction, chunk-based summarization, and a web interface.

## License

MIT. See [LICENSE](LICENSE).
