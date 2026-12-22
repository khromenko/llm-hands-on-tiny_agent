from dotenv import load_dotenv
import os

def get_no_reasoning_ollama_model():   
    load_dotenv(override=True)
    NO_REASON_MODEL_ID = os.getenv('OLLAMA_MODEL_NO_REASON_ID', '')
    return NO_REASON_MODEL_ID

def get_reasoning_ollama_model():
    load_dotenv(override=True)
    REASON_MODEL_ID = os.getenv('OLLAMA_MODEL_REASON_ID', '')
    return REASON_MODEL_ID

def get_embeddings_ollama_model():
    load_dotenv(override=True)
    EMDEDDINGS_MODEL_ID = os.getenv('OLLAMA_MODEL_EMBEDDINGS', '')
    return EMDEDDINGS_MODEL_ID