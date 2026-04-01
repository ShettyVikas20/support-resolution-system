# retrieval/retriever.py
from app.services.pinecone_client import index
from app.ingestion.embedder import get_embedding
from app.config import TOP_K

def retrieve(query):
    emb = get_embedding(query)

    results = index.query(
        vector=emb,
        top_k=TOP_K,
        include_metadata=True,
        filter={
            "status": "Resolved",
            "is_validated": True
        }
    )

    for m in results["matches"]:
        print("Score:", m["score"], "| Text:", m["metadata"]["text"])

        
    return results["matches"]