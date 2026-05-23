from langchain_groq import ChatGroq

from src.config.settings import (
    GROQ_API_KEY,
    MODEL_NAME,
    TEMPERATURE
)


def load_llm():

    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model_name=MODEL_NAME,
        temperature=TEMPERATURE,
        streaming=True
    )

    return llm