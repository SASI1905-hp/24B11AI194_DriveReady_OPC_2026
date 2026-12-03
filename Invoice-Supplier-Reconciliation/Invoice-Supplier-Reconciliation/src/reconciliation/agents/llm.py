from langchain_groq import ChatGroq
from ..config import settings

def get_llm():
    if not settings.groq_api_key:
        raise RuntimeError("Set GROQ_API_KEY in .env to enable LLM features.")
    return ChatGroq(api_key=settings.groq_api_key, model=settings.groq_model, temperature=0)
