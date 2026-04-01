# chains/grounded_chain.py
from app.services.groq_llm import call_groq

def grounded_response(query, matches):
    context = "\n\n".join([m["metadata"]["text"] for m in matches])

    prompt = f"""
You are a support assistant.

Use ONLY the context below to answer.
Cite ticket IDs if possible.

Context:
{context}

Question:
{query}
"""

    return call_groq(prompt)