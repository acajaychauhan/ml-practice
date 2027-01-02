text = ("Shop opens at 9am. Shop closes at 8pm. Sunday is a holiday. "
        "Returns are allowed in 7 days. Keep the bill for returns.")
def make_chunks(text, size=2, overlap=1):
    sentences = [s.strip() for s in text.split(".") if s.strip()]
    chunks = []
    step = size - overlap

    for i in range(0, len(sentences), step):
        chunks.append(". ".join(sentences[i:i+size]) + ".")
        if i + size >= len(sentences):
            break

    return chunks

def words(s):
    return set(s.lower().replace(".", "").replace("?", "").split())

def search(question, chunks):
    return max(chunks, key=lambda c: len(words(question) & words(c)))

chunks = make_chunks(text, overlap=0)

for n, c in enumerate(chunks, 1):
    print(n, c)

print("Best", search("Do I need the bill for returns?", chunks))