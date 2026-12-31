from sentence_transformers import SentenceTransformer
from handbook import CHUNKS
from llm_tools import ask_llm
model = SentenceTransformer("all-MiniLM-L6-v2")
texts = [c["title"] + ". " + c["text"] for c in CHUNKS]

print("Total SOPs:", len(texts))
print(texts[0])

matrix = model.encode(texts, normalize_embeddings=True)

print("Matrix shape:", matrix.shape)
print("First embedding:", matrix[0][:5])

MIN_SCORE = 0.3

def retrieve(question, k=2):
    q = model.encode(question, normalize_embeddings=True)

    scores = matrix @ q

    top = scores.argsort()[::-1][:k]

    return [
        (CHUNKS[i], round(float(scores[i]), 2))
        for i in top
        if scores[i] >= MIN_SCORE
    ]
if __name__ == "__main__":
    questions = [
    "Can I take leave tomorrow?",
    "What is the last date for closing monthly wages?",
    "The press machine has stopped working. What should I do?",
    "Who should be informed if rejection exceeds 5 percent?",
    "When does the MIS team send the daily report?",
    "Can I wear gloves while working?",
    "What is the capital of France?"
]

    for question in questions:
        print("\nQuestion:", question)

        results = retrieve(question)

        for chunk, score in results:
            print(chunk["id"], chunk["title"], score)