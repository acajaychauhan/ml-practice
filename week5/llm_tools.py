import json
import anthropic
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


def parse_json_reply(text):
    """Pull one JSON object out of a reply. Return a dict, or None if it fails."""
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1:
        print("No JSON found in the reply")
        return None
    try:
        return json.loads(text[start:end + 1])
    except json.JSONDecodeError as error:
        print("Not valid JSON:", error)
        return None


FIELDS = {"shift": str, "operator": str, "actual": int, "rejected": int, "downtime_min": int}


def validate_record(record):
    """Return a list of problems. An empty list means the record looks fine."""
    if record is None:
        return ["no data"]
    problems = []
    for name, kind in FIELDS.items():
        if name not in record:
            problems.append(f"missing {name}")
        elif not isinstance(record[name], kind):
            problems.append(f"{name} should be {kind.__name__}")
    if not problems:
        if record["shift"] not in ("A", "B", "C"):
            problems.append("shift must be A, B or C")
        if record["rejected"] > record["actual"]:
            problems.append("rejected is larger than actual")
        if record["actual"] < 0 or record["rejected"] < 0 or record["downtime_min"] < 0:
            problems.append("negative number")

        if record["downtime_min"] > 480:
            problems.append("downtime is longer than a shift")
    return problems