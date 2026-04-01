import os

from dotenv import load_dotenv

load_dotenv(override=True)

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX = "rag-support"

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
print("GROQ_API_KEY:", GROQ_API_KEY)

SIMILARITY_THRESHOLD = 0.51
TOP_K = 5