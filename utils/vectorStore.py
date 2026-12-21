
import faiss
import numpy as np
import json

def insert_embeddings(embedded_chunks):

    # Get embedding vectors
    vectors = []

    for item in embedded_chunks:
        vectors.append(item["embedding"])

    # Convert vectors into NumPy array
    vectors = np.array(vectors, dtype="float32")

    # Create FAISS index
    dimension = vectors.shape[1]
    index = faiss.IndexFlatL2(dimension)

    # Insert vectors into FAISS
    index.add(vectors)

    # Save FAISS index
    faiss.write_index(index, "vector.index")

    # Save original text separately
    metadata = []

    for item in embedded_chunks:
        metadata.append({
            "text": item["text"]
        })

    with open("vector_metadata.json", "w", encoding="utf-8") as file:
        json.dump(metadata, file, indent=4)

    print("Total vectors inserted:", index.ntotal)
    print("Vector dimension:", dimension)
