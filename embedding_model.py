from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embedding(text):
    return model.encode(text)


# Optional test (safe)
if __name__ == "__main__":
    text = "AI resume analyzer"
    emb = get_embedding(text)
    print("Embedding length:", len(emb))
    print(emb[:5])