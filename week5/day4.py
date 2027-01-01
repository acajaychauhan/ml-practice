from sentence_transformers import SentenceTransformer, util

# Step 1: Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Step 2: Store documents
docs = [
    "Our office is closed on Sunday.",
    "Employees get 20 days of paid leave each year.",
    "The canteen serves lunch from 1 pm to 2 pm.",
]

# Step 3: Convert documents into embeddings
doc_vectors = model.encode(docs)

print("Total documents:", len(docs))
print("Vector shape:", doc_vectors.shape)


# Step 4: Create search function
def search(question):
    q_vector = model.encode(question)

    scores = util.cos_sim(q_vector, doc_vectors)[0]

    best = int(scores.argmax())

    return docs[best], float(scores[best])


# Step 5: Create RAG answer function
def answer_question(question):

    context, score = search(question)

    print("\nQuestion:", question)
    print("Score:", round(score, 2))

    if score < 0.3:
        return "I don't know"

    prompt = f"""
Answer using only this context.

Context: {context}

Question: {question}

Answer:
"""

    return prompt


# Step 6: Test questions
questions = [
    "How many holidays can I take?",
    "What is the wifi password?",
    "When does the canteen serve lunch?"
]

for question in questions:
    print("\n" + "=" * 50)
    result = answer_question(question)
    print(result)