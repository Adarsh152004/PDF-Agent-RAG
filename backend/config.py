import os 
from dotenv import load_dotenv

load_dotenv()

# vector database config
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME", "rag-index")
PINECONE_ENVIRONMENT = os.getenv("PINECONE_ENVIRONMENT", "us-east-1")

# embedding model config
EMDED_MODEL = os.getenv("EMBEDD_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

# groq api config
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# tavily api config
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# PATHS config
DOC_SOURCE_DIR = os.getenv("DOC_SOURCE_DIR", "data")