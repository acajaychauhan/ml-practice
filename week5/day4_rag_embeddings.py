from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

docs = [
    "Our office is closed on Sunday.",
    "Employees get 20 days of paid leave each year.",
    "The canteen serves lunch from 1 pm to 2 pm.",
]

doc_vectors = model.encode(docs)

print("Total documents:", len(docs))
print("Vector shape:", doc_vectors.shape)

def search(question):
    q_vector = model.encode(question)
    scores = util.cos_sim(q_vector, doc_vectors)[0]
    best = int(scores.argmax())
    return docs[best], float(scores[best])

question = "How many holidays can I take?"

context, score = search(question)

print("Best matching document:", context)
print("Similarity score:", round(score, 2))

question = "What is the wifi password?"

context, score = search(question)

if score < 0.3:
    print("I don't know")
else:
    print("Best matching document:", context)

print("Score:", round(score, 2))

question = "How many holidays can I take"

context, score = search(question)
if score < 0.3:
    print("I don't know")
else:
    prompt = f"""
Answer using only this context.
Context: {context}
Question: {question}
Answer:
"""
    print(prompt)
print("Score:", round(score, 2))
