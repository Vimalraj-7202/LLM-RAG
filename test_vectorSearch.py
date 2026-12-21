
from utils.vectorSearch import vector_search


def test_vector_search():

    query = "How many annual leave days can an employee take?"

    results = vector_search(query, top_k=3)

    print("\nUser Query:", query)

    for index, result in enumerate(results):
        print(f"\nResult {index + 1}:")
        print("Text:", result["text"])
        print("Distance:", result["distance"])



