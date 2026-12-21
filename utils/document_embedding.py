from database import data
from utils.embedding import generate_embedding

def documentembedding():
    document_embeddings=[]
    for doc in data.documents:
        result=generate_embedding(
            doc["content"]
        )
        document_embeddings.append({
            "id":doc["id"],
            "content":doc["content"],
            "embedding":result["embedding"]
        })
        print("Document ID:",doc["id"])
        print("Dimensions:",result["dimensions"])

    return document_embeddings