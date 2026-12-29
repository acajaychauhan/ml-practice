from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from llm_tools import ask_llm

CHUNKS = [
    {
        "id": "SOP-01",
        "title": "Rejection limit",
        "text": "If a shift's rejection rate goes above 5 percent, the supervisor must stop the line and inform the quality head before restarting."
    },
    {
        "id": "SOP-02",
        "title": "Shift timings",
        "text": "Shift A runs from 6 am to 2 pm, shift B from 2 pm to 10 pm and shift C from 10 pm to 6 am."
    },
    {
        "id": "SOP-03",
        "title": "Overtime",
        "text": "Overtime is paid at double the normal piece rate."
    },
    {
        "id": "SOP-04",
        "title": "Machine breakdown",
        "text": "If a machine stops working, inform the maintenance department immediately."
    }
]
texts = [
    c["title"] + ". " + c["text"]
    for c in CHUNKS
]

vectorizer = TfidfVectorizer(stop_words="english")

matrix = vectorizer.fit_transform(texts)

print(matrix.shape)

MIN_SCORE = 0.2


def retrieve(question, k=2):

    q = vectorizer.transform([question])

    scores = cosine_similarity(q, matrix)[0]

    top = scores.argsort()[::-1][:k]

    return [
        (CHUNKS[i], round(float(scores[i]), 2))
        for i in top
        if scores[i] >= MIN_SCORE
    ]
question = "What should I do if the machine stops?"

results = retrieve(question)

print(results)