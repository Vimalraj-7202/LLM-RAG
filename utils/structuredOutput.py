import os
from pydantic import BaseModel
from typing import List
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

class StructuredResponse(BaseModel):
    topic: str
    definition: str
    features: List[str]
    code_example: str


async def structured_question(question: str):

    response = await client.aio.models.generate_content(
        model="gemini-3.8-flash",
        contents=question,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=StructuredResponse,
            temperature=0.2
        )
    )

    result = response.parsed

    return result.model_dump()