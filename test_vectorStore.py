
from utils.chunkEmbedding import generate_chunk_embedding
from utils.documentLoader import load_document
from utils.textChunk import text_chunk
from utils.vectorStore import insert_embeddings


def test_vector_store():

    file_path = "C:/projects/LLM/documents/employeeleavepolicy.pdf"

    document = load_document(file_path)

    chunks = text_chunk(
        document["content"],
        chunk_size=100,
        chunk_overlap=20
    )

    embedded_chunks = generate_chunk_embedding(chunks)

    insert_embeddings(embedded_chunks)
