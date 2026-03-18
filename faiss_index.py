import faiss
import numpy as np

def create_index(embeddings):

    dim = len(embeddings[0])

    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings))

    return index


def search(index, query_embedding, k=5):

    D, I = index.search(query_embedding.reshape(1, -1), k)

    return D[0], I[0]