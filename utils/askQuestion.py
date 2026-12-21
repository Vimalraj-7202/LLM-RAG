
import os
from google import genai
from dotenv import load_dotenv
from google.genai import types

from utils.chatHistory import conversation_history, get_recent_history

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

SYSTEM_INSTRUCTION = """
You are a senior MERN stack developer.

Rules:
1. Answer MERN stack-related questions.
2. Explain concepts in simple English.
3. Always provide practical examples.
4. Include code examples when relevant.
"""


# Normal Gemini response
async def ask_question(question: str):

    # Store user question
    conversation_history.append(
        types.Content(
            role="user",
            parts=[types.Part(text=question)]
        )
    )

    # Get recent conversation history
    recent_history = get_recent_history()

    print("Total Messages:", len(conversation_history))
    print("Messages Sent to Gemini:", len(recent_history))

    temperature = 0.0
    top_k = 40
    top_p = 0.9

    print("Temperature:", temperature)
    print("Top-K:", top_k)
    print("Top-P:", top_p)

    # Generate complete Gemini response
    response = await client.aio.models.generate_content(
        model="gemini-3.8-flash",
        contents=recent_history,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=temperature,
            top_k=top_k,
            top_p=top_p
        )
    )

    # Get token usage
    usage = response.usage_metadata

    prompt_tokens = usage.prompt_token_count
    response_tokens = usage.candidates_token_count
    total_tokens = usage.total_token_count

    print("Prompt Tokens:", prompt_tokens)
    print("Response Tokens:", response_tokens)
    print("Total Tokens:", total_tokens)

    # Store Gemini response
    conversation_history.append(
        types.Content(
            role="model",
            parts=[types.Part(text=response.text)]
        )
    )

    return {
        "question": question,
        "answer": response.text,
        "token_usage": {
            "prompt_tokens": prompt_tokens,
            "response_tokens": response_tokens,
            "total_tokens": total_tokens
        }
    }


# Streaming Gemini response
async def stream_question(question: str):

    # Store user question
    conversation_history.append(
        types.Content(
            role="user",
            parts=[types.Part(text=question)]
        )
    )

    # Get recent conversation history
    recent_history = get_recent_history()

    print("Total Messages:", len(conversation_history))
    print("Messages Sent to Gemini:", len(recent_history))

    temperature = 0.0
    top_k = 40
    top_p = 0.9

    # Generate streaming response
    response_stream = await client.aio.models.generate_content_stream(
        model="gemini-3.8-flash",
        contents=recent_history,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=temperature,
            top_k=top_k,
            top_p=top_p
        )
    )

    full_response = ""

    # Receive response chunk by chunk
    async for chunk in response_stream:

        if chunk.text:
            print("Received chunk:",chunk.text)
            full_response += chunk.text

            # Send chunk to client
            yield chunk.text

    # Store complete response in conversation history
    conversation_history.append(
        types.Content(
            role="model",
            parts=[types.Part(text=full_response)]
        )
    )

    print("Streaming completed!")
