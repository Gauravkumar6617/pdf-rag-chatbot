from pydantic_settings import BaseSettings, SettingsConfigDict
import os
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    GROK_API_KEY: str

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

Setting = Settings()

# API Configuration
API_HOST = "0.0.0.0"
API_PORT = 8000
API_RELOAD = True

# ChromaDB Configuration
CHROMA_DB_PATH = ".chroma/"
COLLECTION_NAME = "my_collection"

# Embedding Model
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# LLM Configuration
LLM_MODEL = "llama-3.3-70b-versatile"
LLM_API_BASE = "https://api.groq.com/openai/v1"

# RAG Configuration
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
TOP_K_RESULTS = 3

# PDF Processing
ENABLE_TEXT_CLEANING = True
