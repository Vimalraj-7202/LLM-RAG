import faiss
import numpy as np
import json
from utils.embedding import generate_embedding


def vector_search(query: str, top_k: int = 3):

    # Load existing FAISS index
    index = faiss.read_index("vector.index")

    # Load original chunk metadata
    with open("vector_metadata.json", "r", encoding="utf-8") as file:
        metadata = json.load(file)

    # Generate query embedding
    result = generate_embedding(query)

    query_vector = np.array(
        [result["embedding"]],
        dtype="float32"
    )

    # Avoid requesting more results than stored vectors
    k = min(top_k, index.ntotal)

    if k == 0:
        return []

    # Search FAISS
    distances, indices = index.search(query_vector, k)

    # Retrieve matching text
    retrieved_chunks = []

    for i in range(k):
        index_position = int(indices[0][i])

        if index_position == -1:
            continue

        retrieved_chunks.append({
            "text": metadata[index_position]["text"],
            "distance": float(distances[0][i])
        })

    return retrieved_chunks
