
from sentence_transformers import SentenceTransformer
from handbook import CHUNKS

# STEP 1: Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# STEP 2: Prepare SOP text
texts = [
    c["title"] + ". " + c["text"]
    for c in CHUNKS
]

# STEP 3: Generate embeddings
matrix = model.encode(
    texts,
    normalize_embeddings=True
)

MIN_SCORE = 0.3


# STEP 4: Semantic retrieval
def retrieve(question, k=2):

    q = model.encode(
        question,
        normalize_embeddings=True
    )

    scores = matrix @ q

    top = scores.argsort()[::-1][:k]

    return [
        (CHUNKS[i], round(float(scores[i]), 2))
        for i in top
        if scores[i] >= MIN_SCORE
    ]


# EXERCISE 1: Build prompt
def build_prompt(question, results):

    context = ""

    for chunk, score in results:

        context += (
            f"\nSOP ID: {chunk['id']}\n"
            f"SOP Title: {chunk['title']}\n"
            f"SOP Text: {chunk['text']}\n"
        )

    prompt = f"""
You are a company SOP assistant.

Answer the user's question using only
the provided SOP information.

If the answer is not available in the SOPs,
say: Not found in the SOPs.

Context:
{context}

Question: {question}

Answer:
"""

    return prompt


# EXERCISE 2: Answer function
def answer(question, k=2):

    results = retrieve(question, k)

    if not results:
        return "Not found in the SOPs."

    print("\nRetrieved SOPs:")

    for chunk, score in results:
        print(
            chunk["id"],
            chunk["title"],
            score
        )

    prompt = build_prompt(question, results)

    return prompt


# EXERCISES 3, 4 AND 5: Testing
if __name__ == "__main__":

    questions = [
        "What is the rejection limit?",
        "How is overtime paid?",
        "What is the canteen menu?",
        "Who do I call when equipment fails?",
        "What is the overtime rate for shift B?"
    ]

    for question in questions:

        print("\n" + "=" * 60)
        print("QUESTION:", question)

        # Bonus question gets top 5 results
        if question == "What is the overtime rate for shift B?":
            response = answer(question, k=5)
        else:
            response = answer(question)

        print("\nRESPONSE:")
        print(response)
