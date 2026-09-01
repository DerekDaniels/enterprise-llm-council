from langchain_community.llms import Ollama
from dotenv import load_dotenv
import os

load_dotenv()

def get_llm(model_env_var: str):
    model = os.getenv(model_env_var, "llama3:8b")
    return Ollama(
        model=model,
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=0.7,
    )
