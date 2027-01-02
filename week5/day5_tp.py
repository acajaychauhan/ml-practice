
import json
import math
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# =====================================
# STEP 1: LOAD API KEY AND CONNECT GEMINI
# =====================================

load_dotenv(Path(__file__).resolve().parent / ".env")
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


# =====================================
# STEP 2: SHOP INFORMATION
# =====================================

TEXT = (
    "Shop opens at 9 am. Shop closes at 8 pm. Sunday is a holiday. "
    "Returns are allowed in 7 days. Keep the bill for returns. "
    "Delivery is free above 500 rupees."
)


# =====================================
# STEP 3: CHUNKING
# =====================================

def make_chunks(text, size=2, overlap=1):

    sentences = [
        x.strip()
        for x in text.split(".")
        if x.strip()
    ]

    chunks = []
    step = size - overlap

    for i in range(0, len(sentences), step):

        chunk = ". ".join(sentences[i:i + size]) + "."

        chunks.append(chunk)

        if i + size >= len(sentences):
            break

    return chunks


# =====================================
# STEP 4: KEYWORD SEARCH
# =====================================

def words(text):

    return set(
        text.lower()
        .replace(".", "")
        .replace("?", "")
        .replace(",", "")
        .split()
    )


def keyword_search(question, chunks):

    scores = [
        len(words(question) & words(chunk))
        for chunk in chunks
    ]

    if max(scores) == 0:
        return None

    return scores.index(max(scores)) + 1


# =====================================
# STEP 5: GEMINI EMBEDDINGS
# =====================================

def embed(texts):

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts
    )

    return [
        item.values
        for item in response.embeddings
    ]


# =====================================
# STEP 6: COSINE SIMILARITY
# =====================================

def cosine(a, b):

    dot = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(y * y for y in b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0

    return dot / (magnitude_a * magnitude_b)


# =====================================
# STEP 7: READ JSON RESPONSE
# =====================================

def read_json(text):

    try:

        start = text.index("{")
        end = text.rindex("}") + 1

        data = json.loads(text[start:end])

        if not isinstance(data, dict):
            raise ValueError("JSON must be an object")

        if not isinstance(data.get("answer"), str):
            raise ValueError("Answer must be text")

        if not isinstance(data.get("found"), bool):
            raise ValueError("Found must be true or false")

        return data

    except (ValueError, TypeError, json.JSONDecodeError):

        return {
            "answer": "I do not know.",
            "found": False
        }


# =====================================
# STEP 8: HYBRID RAG CHATBOT
# =====================================

def ask(question, chunks, vectors):

    # A. EMBEDDING SEARCH

    question_vector = embed([question])[0]

    ranked = sorted(
        range(len(chunks)),
        key=lambda i: cosine(question_vector, vectors[i]),
        reverse=True
    )

    top_indices = ranked[:2]


    # B. KEYWORD SEARCH

    keyword_chunk = keyword_search(question, chunks)


    # C. COMBINE BOTH SEARCH RESULTS

    selected = top_indices.copy()

    if keyword_chunk is not None:

        keyword_index = keyword_chunk - 1

        if keyword_index not in selected:
            selected.append(keyword_index)


    # D. PREPARE CONTEXT

    context = "\n".join(
        chunks[index]
        for index in selected
    )


    # E. SEND CONTEXT TO GEMINI

    prompt = f"""
You are a helpful shop assistant.

Answer the question using ONLY the information
provided in the context.

Do not invent shop policies or information.

If the context does not contain the answer,
return "I do not know." and set found to false.

If the answer is available, provide a clear answer
and set found to true.

Reply with valid JSON only:
{{"answer": "your answer", "found": true}}

Context:
{context}

Question:
{question}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )


    # F. READ GEMINI JSON

    data = read_json(response.text)

    if not data["found"]:
        data["answer"] = "I do not know."


    # G. ADD RETRIEVAL INFORMATION

    data["embedding_chunk"] = ranked[0] + 1
    data["keyword_chunk"] = keyword_chunk

    return data


# =====================================
# STEP 9: CREATE CHUNKS AND EMBEDDINGS
# =====================================

chunks = make_chunks(TEXT)

print("\nSHOP CHUNKS:")

for number, chunk in enumerate(chunks, 1):
    print(number, chunk)

vectors = embed(chunks)

print("\nTotal chunks:", len(chunks))
print("Total embedding vectors:", len(vectors))
print("Numbers in each vector:", len(vectors[0]))


# =====================================
# STEP 10: TEST THE CHATBOT
# =====================================

questions = [
    "Do I need the bill for returns?",
    "Is delivery free above 500 rupees?",
    "Do you sell shoes?",
    "Can I get my money back?",
    "When does the shop open?"
]

print("\nCHATBOT RESULTS:")

for question in questions:

    result = ask(question, chunks, vectors)

    print("\nQuestion:", question)
    print("Answer:", result["answer"])
    print("Found:", result["found"])
    print("Embedding chunk:", result["embedding_chunk"])
    print("Keyword chunk:", result["keyword_chunk"])
