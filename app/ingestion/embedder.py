# ingestion/embedder.py
import ollama

def get_embedding(text: str):
    response = ollama.embed(
        model='nomic-embed-text-v2-moe',
        input=text
    )
    return response["embeddings"][0]