from utils.embedding import generate_embedding
from utils.cosineSimilarity import calculate_similarity


def test_similarity():

    sentence1 = "What is React?"
    sentence2 = "Explain React JavaScript library."
    sentence3 = "How to cook chicken biryani?"

    result1 = generate_embedding(sentence1)
    result2 = generate_embedding(sentence2)
    result3 = generate_embedding(sentence3)

    similarity1 = calculate_similarity(
        result1["embedding"],
        result2["embedding"]
    )

    similarity2 = calculate_similarity(
        result1["embedding"],
        result3["embedding"]
    )

    print("Sentence 1:", sentence1)
    print("Sentence 2:", sentence2)
    print("Similarity 1:", similarity1)

    print("\nSentence 1:", sentence1)
    print("Sentence 3:", sentence3)
    print("Similarity 2:", similarity2)


test_similarity()