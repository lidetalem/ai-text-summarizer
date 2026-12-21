"""Summarize a short sample passage."""
from dotenv import load_dotenv
from src.summarizer import TextSummarizer

load_dotenv()

sample = """Renewable energy comes from sources that naturally replenish, such as sunlight, wind, and moving water. These sources can reduce dependence on fossil fuels, although their availability can vary by location and weather. Energy storage and better electricity networks help make renewable power more reliable."""
print(TextSummarizer().summarize(sample, length="short", style="bullets"))
