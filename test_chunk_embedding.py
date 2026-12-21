from utils.chunkEmbedding import generate_chunk_embedding
from utils.documentLoader import load_document
from utils.textChunk import text_chunk

def test_generate_chunk_embedding():

    file_path = "C:/projects/LLM/documents/employeeleavepolicy.pdf"

    # Step 1: Load document
    document = load_document(file_path)

    # Step 2: Split document into chunks
    chunks = text_chunk(
        document["content"],
        chunk_size=100,
        chunk_overlap=20
    )

    print("Total chunks:", len(chunks))

    # Step 3: Generate embeddings for each chunk
    embedded_chunks = generate_chunk_embedding(chunks)

    # Step 4: Display results
    for index, item in enumerate(embedded_chunks):
        print(f"\nChunk {index + 1}:")
        print("Text:", item["text"])
        print("Embedding dimensions:", len(item["embedding"]))


