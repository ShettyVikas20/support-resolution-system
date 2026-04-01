# chains/fallback_chain.py
from app.services.groq_llm import call_groq

def fallback_response(query):
    prompt = f"""
Answer the question as a general IT support suggestion.

Make it clear this is NOT from internal records.

Question:
{query}
"""
    return call_groq(prompt)