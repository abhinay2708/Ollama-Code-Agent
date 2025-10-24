from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_models import ChatOllama
from langchain_core.runnables import RunnableLambda

def create_agent(model_name: str = "llama3.2", temperature: float = 0.0):
    """Create a simple LangChain agent using Ollama and LCEL."""
    llm = ChatOllama(model=model_name, temperature=temperature)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful coding assistant."),
        ("human", "{input}")
    ])

    chain = prompt | llm
    return chain