# run_ingestion.py
from app.ingestion.loader import load_data
from app.ingestion.transformer import transform_ticket
from app.ingestion.embedder import get_embedding
from app.services.pinecone_client import index

data = load_data()

vectors = []

for ticket in data:
    docs = transform_ticket(ticket)

    for doc in docs:
        emb = get_embedding(doc["text"])

        vectors.append({
            "id": doc["id"],
            "values": emb,
            # "metadata": doc["metadata"] | {"text": doc["text"]}
            "metadata": {**doc["metadata"], "text": doc["text"]}
        })

index.upsert(vectors=vectors)
print("✅ Ingestion complete")