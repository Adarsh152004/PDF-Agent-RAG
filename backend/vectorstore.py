# rag_agent_app/backend/vectorstore.py

import os
from pinecone import Pinecone, ServerlessSpec
from langchain_pinecone import PineconeVectorStore
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import PINECONE_API_KEY

# Initialize Pinecone client
pc = Pinecone(api_key=PINECONE_API_KEY)

# Define constants
INDEX_NAME = "langgraph-rag-index"  # Must match your actual Pinecone index name

# Initialize embeddings model
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


# --- Function: Ensure index exists ---
def ensure_index_exists():
    """Ensure the Pinecone index exists; create it if missing."""
    existing_indexes = [idx["name"] for idx in pc.list_indexes()]
    if INDEX_NAME not in existing_indexes:
        print(f"Creating new Pinecone index: {INDEX_NAME} ...")
        pc.create_index(
            name=INDEX_NAME,
            dimension=384,  # matches MiniLM-L6-v2 embedding dimension
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )
        print(f"✅ Created new Pinecone index: {INDEX_NAME}")


# --- Function: Get retriever ---
def get_retriever():
    """Initializes and returns a retriever for the Pinecone vector store."""
    ensure_index_exists()
    index = pc.Index(INDEX_NAME)
    vectorstore = PineconeVectorStore(index=index, embedding=embeddings, text_key="text")
    return vectorstore.as_retriever()


# --- Function: Add document to vector store ---
def add_document_to_vectorstore(text_content: str):
    """Splits the text, embeds chunks, and adds them to Pinecone."""
    if not text_content:
        raise ValueError("Document content cannot be empty.")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True,
    )

    # Split into chunks
    documents = text_splitter.create_documents([text_content])
    print(f"Splitting document into {len(documents)} chunks for indexing...")

    ensure_index_exists()
    index = pc.Index(INDEX_NAME)

    # Create vector store and add documents
    vectorstore = PineconeVectorStore(index=index, embedding=embeddings, text_key="text")
    vectorstore.add_documents(documents)

    print(f"✅ Successfully added {len(documents)} chunks to Pinecone index '{INDEX_NAME}'.")
