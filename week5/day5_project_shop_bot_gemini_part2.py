
import math
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.5-flash-lite"

TEXT = (
    "Shop opens at 9 am. Shop closes at 8 pm. Sunday is a holiday. "
    "Returns are allowed in 7 days. Keep the bill for returns. "
    "Delivery is free above 500 rupees."
)


# STEP 1: CHUNKING
def make_chunks(text, size=2, overlap=1):
    sentences = [x.strip() for x in text.split(".") if x.strip()]
    chunks = []
    step = size - overlap

    for i in range(0, len(sentences), step):
        chunk = ". ".join(sentences[i:i+size]) + "."
        chunks.append(chunk)

        if i + size >= len(sentences):
            break

    return chunks


# STEP 2: EMBEDDINGS
def embed(texts):
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts
    )

    return [item.values for item in response.embeddings]


# STEP 3: COSINE SIMILARITY
def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(y * y for y in b))

    return dot / (magnitude_a * magnitude_b)


# STEP 4: GEMINI ANSWER GENERATION
def generate_answer(question, context):

    prompt = f"""
You are a helpful shop assistant.

Answer the question using ONLY the information in the context.

Give a complete answer in 1 or 2 sentences.
Include important conditions.

If the context does not contain the answer, say:
I do not know.

Context:
{context}

Question:
{question}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# STEP 5: CREATE CHUNKS AND VECTORS
chunks = make_chunks(TEXT)

for number, chunk in enumerate(chunks, 1):
    print(number, chunk)

vectors = embed(chunks)

print("Number of chunks:", len(chunks))
print("Number of embedding vectors:", len(vectors))
print("Numbers in first vector:", len(vectors[0]))


# STEP 6: ASK A QUESTION
question = "Can I give back an item?"

question_vector = embed([question])[0]

scores = [
    cosine(question_vector, vector)
    for vector in vectors
]

for i, score in enumerate(scores, 1):
    print(f"Chunk {i}: {score:.4f}")


# STEP 7: FIND TOP 2 MATCHES

top_indices = sorted(
    range(len(scores)),
    key=lambda i: scores[i],
    reverse=True
)[:2]

print("\nTop 2 matching chunks:")

for index in top_indices:
    print("Chunk:", index + 1)
    print("Score:", round(scores[index], 4))
    print("Text:", chunks[index])


# STEP 8: COMBINE TOP 2 CHUNKS

context = "\n".join(
    chunks[index] for index in top_indices
)

print("\nRetrieved context:")
print(context)


# STEP 9: GENERATE ANSWER

answer = generate_answer(question, context)

print("\nBot:", answer)
