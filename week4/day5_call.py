import anthropic
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()   # reads ANTHROPIC_API_KEY from .env


def ask_llm(prompt, max_tokens=1000):
    """Send one question to the model. Return the text, or None if it fails."""
    try:
        message = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": prompt}],
        )
    except anthropic.APIError as error:
        print("API error:", error)
        return None
    if message.stop_reason == "max_tokens":
        print("Warning: the reply was cut off. Raise max_tokens.")
    return "".join(block.text for block in message.content if block.type == "text")


# Part 1: a plain question
print(ask_llm("Explain MAE in two sentences."))

# Part 2: pandas does the numbers, the model writes the words
df = pd.read_csv("week2/production_clean.csv")
summary = df.groupby("shift")[["actual", "rejected"]].sum()
print(summary)

prompt = f"""You are helping an MIS executive.

Here is the production summary by shift:

{summary.to_string()}

Write a three-sentence summary for management.
Use only the numbers above.
Do not invent information.
"""
print(ask_llm(prompt))