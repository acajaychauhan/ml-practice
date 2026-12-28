import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("ANTHROPIC_API_KEY")

if key is None:
    print("No key found. Check the .env file.")
else:
    print("Key loaded. It starts with:", key[:7],
          "and has", len(key), "characters")

