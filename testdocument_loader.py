from utils.documentLoader import load_documents
from utils.textChunk import text_chunk


def doc_loader():

    file_paths = [
        "C:/projects/LLM/documents/employeeleavepolicy.pdf",
        "C:/projects/LLM/documents/pythoninfo.txt"
    ]

    results = load_documents(file_paths)

    for result in results:

        print("\nFile:", result["metadata"]["source"])

        chunks = text_chunk(
            result["content"],
            chunk_size=100,
            chunk_overlap=20
        )

        for index, chunk in enumerate(chunks):
            print(f"\nChunk {index + 1}:")
            print(chunk)

        print("\nMetadata:", result["metadata"])


