import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm():
    """
    Central LLM configuration for the project manager system.
    Changing provider or model should only require editing this file.
    """
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env")

    return ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0
    )
