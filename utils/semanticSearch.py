from utils.embedding import generate_embedding
from utils.document_embedding import documentembedding
from utils.cosineSimilarity import calculate_similarity


def semantic_search(query:str):
    query_result=generate_embedding(query)
    qurey_embedding=query_result["embedding"]
    documents=documentembedding()
    results=[]
    for doc in documents:
        similarity=calculate_similarity(
            qurey_embedding,
            doc["embedding"]
        )
        results.append({
            "id":doc["id"],
            "content":doc["content"],
            "similarity":similarity
        })
    results.sort(key=lambda x:x["similarity"],reverse=True)
    return results[:3]
