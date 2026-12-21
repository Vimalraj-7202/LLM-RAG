import os
from dotenv import load_dotenv
from google import genai



load_dotenv()

client=genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_embedded(text:str):
    response=client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )
    embedded_value=response.embeddings[0].values
    return {
    "text": text,
    "embedding": embedded_value,
    "dimensions": len(embedded_value)
}