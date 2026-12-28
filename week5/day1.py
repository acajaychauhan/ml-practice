import pandas as pd
from llm_tools import parse_json_reply, validate_record

replies = [
    '{"shift": "A", "operator": "Ramesh", "actual": 960, "rejected": 22, "downtime_min": 15}',
    '```json\n{"shift": "B", "operator": "Suresh", "actual": 1010, "rejected": 31, "downtime_min": 0}\n```',
    'Here is the data:\n{"shift": "C", "operator": "Mahesh", "actual": 880, "rejected": 40, "downtime_min": 45}\nAnything else?',
    '{"shift": "B", "operator": "Dinesh", "actual": 1100, "rejected": 12, "downtime_min": "none"}',
    '{"shift": "A", "operator": "Rakesh", "actual": 900, "rejected": 960, "downtime_min": 0}',
    "{'shift': 'A', 'operator': 'Mahesh'}",
    '{"shift": "D", "operator": "Ramesh", "actual": 950, "rejected": 20, "downtime_min": 10}',
    '{"shift": "B", "operator": "Suresh", "actual": 950, "rejected": 20, "downtime_min": 600}'
]

rows = []
for number, reply in enumerate(replies, start=1):
    record = parse_json_reply(reply)
    problems = validate_record(record)
    if problems:
        print("Reply", number, "needs checking:", problems)
    else:
        rows.append(record)

print(pd.DataFrame(rows))
# The model correctly extracted the first four notes.
# Note 5 was flagged because rejected pieces were
# greater than actual production.