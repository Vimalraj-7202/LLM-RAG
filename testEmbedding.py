from utils.embedding import generate_embedding

def test_embedding():

    sentences = [
        "What is React?",
        "Explain React JavaScript library.",
        "How to cook chicken biryani?"
    ]

    embeddings = []

    for sentence in sentences:
        result = generate_embedding(sentence)

        embeddings.append(result["embedding"])

        print("\nText:", sentence)
        print("Dimensions:", result["dimensions"])

    print("\nTotal embeddings generated:", len(embeddings))


test_embedding()