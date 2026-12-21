from utils.document_embedding import documentembedding


def test_document_embedding():

    results = documentembedding()

    print("\nTotal Documents:", len(results))

    print("\nFirst Document:")
    print("ID:", results[0]["id"])
    print("Content:", results[0]["content"])
    print("Dimensions:", len(results[0]["embedding"]))


