from dotenv import load_dotenv
import os

def load_env():
    load_dotenv(override=True)

def get_no_reasoning_gemma3_ollama_model():   
    load_dotenv(override=True)
    OLLAMA_MODEL_NO_REASON_GEMMA3_ID = os.getenv('OLLAMA_MODEL_NO_REASON_GEMMA3_ID', '')
    return OLLAMA_MODEL_NO_REASON_GEMMA3_ID

def get_reasoning_qwen3_ollama_model():
    load_dotenv(override=True)
    OLLAMA_MODEL_REASON_QWEN3_ID = os.getenv('OLLAMA_MODEL_REASON_QWEN3_ID', '')
    return OLLAMA_MODEL_REASON_QWEN3_ID

def get_embeddings_gemma_ollama_model():
    load_dotenv(override=True)
    OLLAMA_MODEL_EMBEDDINGS = os.getenv('OLLAMA_MODEL_EMBEDDINGS', '')
    return OLLAMA_MODEL_EMBEDDINGS