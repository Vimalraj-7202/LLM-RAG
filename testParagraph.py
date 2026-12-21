from utils.embedding import generate_embedding

def test_paragraph():
    sentence="An AI Engineer is a software professional who designs, develops, and implements intelligent applications using Artificial Intelligence, Machine Learning, and Large Language Models (LLMs). AI Engineers work with technologies such as Python, FastAPI, OpenAI, Gemini, LangChain, and Vector Databases to build applications that can understand user queries, generate human-like responses, analyze documents, and automate complex tasks. They develop solutions using concepts like Prompt Engineering, Retrieval-Augmented Generation (RAG), embeddings, semantic search, and AI agents. Their primary goal is to integrate AI capabilities into real-world applications, making software smarter, more efficient, and user-friendly."

    embedding=generate_embedding(sentence)
    result=embedding
    print("Paragraph:",result["embedding"])
    print("Dimensions:",result["dimensions"])
    print("First 10 values",result["embedding"][:10])