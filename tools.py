# tools.py
from typing import Optional
import os
from langchain_ollama import ChatOllama
from langchain.schema import SystemMessage, HumanMessage
from langchain.tools import tool

DEFAULT_OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

def _get_chat_model(model_name: Optional[str] = None, temperature: float = 0.0):
    """Instantiate an Ollama chat model"""
    return ChatOllama(model=model_name or DEFAULT_OLLAMA_MODEL, temperature=temperature)

@tool
def write_code(task: str, language: str, model_name: Optional[str] = None) -> str:
    """Generate source code for a task in the given programming language."""
    chat_model = _get_chat_model(model_name)
    messages = [
        SystemMessage(content=f"You are an expert software engineer. Write {language} code for the task below. Provide only the code."),
        HumanMessage(content=task),
    ]
    response = chat_model.invoke(messages)
    return getattr(response, "content", str(response))

@tool
def explain_code(code: str, language: str, model_name: Optional[str] = None) -> str:
    """Explain what the provided source code does."""
    chat_model = _get_chat_model(model_name, temperature=0.2)
    messages = [
        SystemMessage(content=f"You are an expert software engineer. Explain this {language} code clearly."),
        HumanMessage(content=code),
    ]
    response = chat_model.invoke(messages)
    return getattr(response, "content", str(response))
