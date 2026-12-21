from utils.embedding import generate_embedding

def generate_chunk_embedding(chunks:list):
    embedded_chunks=[]
    for chunk in chunks:
        result=generate_embedding(chunk)
        embedded_chunks.append({
            "text":chunk,
            "embedding": result["embedding"],
            "dimensions": result["dimensions"]
        })
    return embedded_chunks

