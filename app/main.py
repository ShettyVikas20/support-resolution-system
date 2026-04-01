# main.py
from fastapi import FastAPI
from app.retrieval.retriever import retrieve
from app.core.router import route
from app.chains.grounded_chain import grounded_response
from app.chains.fallback_chain import fallback_response

app = FastAPI()

@app.post("/ask")
def ask(query: str):
    matches = retrieve(query)

    decision = route(matches)

    if decision == "grounded":
        answer = grounded_response(query, matches)
        label = "✅ Grounded"
    else:
        answer = fallback_response(query)
        label = "⚠️ Suggested"

    return {
        "answer": answer,
        "label": label,
        "sources": [m["metadata"]["ticket_id"] for m in matches]
    }