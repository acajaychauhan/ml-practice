import pandas as pd

from llm_tools import (
    ask_llm,
    parse_json_reply,
    validate_record
)


NOTES = [
    "Shift A, Ramesh: made 960 pieces, 22 rejected. Machine stopped for 15 minutes.",

    "B shift - Suresh finished 1010 pcs with 31 rejects, no stoppage.",

    "Shift C, Mahesh did 880 pieces, rejection 40, power cut 45 min.",

    "Dinesh (shift B) 1100 produced, 12 rejected, downtime 0.",

    "Shift A Rakesh - did 900 pcs, 960 rejected, no stops."
]


def build_prompt(note):

    return f"""
    Extract production data from this shift note.

    Return only one JSON object.

    Required fields:
    - shift: string
    - operator: string
    - actual: integer
    - rejected: integer
    - downtime_min: integer

    Use only the information given.

    Example:
    {{"shift": "A", "operator": "Ramesh",
      "actual": 960, "rejected": 22,
      "downtime_min": 15}}

    Note: {note}
    """


rows = []

for note in NOTES:

    reply = ask_llm(build_prompt(note))

    if reply is None:
        print("Skipped:", note)
        continue

    record = parse_json_reply(reply)

    problems = validate_record(record)

    if problems:
        print("Needs checking:", problems)

    else:
        rows.append(record)


df = pd.DataFrame(rows)

print(df)