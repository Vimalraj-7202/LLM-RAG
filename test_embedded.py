from utils.embedd_text import generate_embedded

def test_embedded():

    sentences=[
        "what is MongoDB",
        "Explain express js",
        "How to drive a cycle"
    ]
    embedded=[]

    for sentence in sentences:
        result=generate_embedded(sentence)
        embedded.append(result["embedding"])
        print("\nText:", sentence)
        print("Dimensions:", result["dimensions"])
    print("\nTotal embeddings generated:",len(embedded))
