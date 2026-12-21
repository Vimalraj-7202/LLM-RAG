from utils.semanticSearch import semantic_search


def test_search():

    query = "What language is used for AI development?"

    results = semantic_search(query)

    print("\nUser Query:", query)
    print("\nSearch Results:")

    for result in results:
        print("\nDocument ID:", result["id"])
        print("Content:", result["content"])
        print("Similarity:", result["similarity"])


