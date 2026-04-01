# 🤖 AI Support Resolution System (Grounded RAG)

An AI-powered support assistant that retrieves **validated solutions
from past incidents and KB articles** instead of hallucinating answers.

------------------------------------------------------------------------

## 🚀 Features

-   ✅ Grounded responses from historical tickets\
-   ⚠️ Fallback to LLM when no reliable data found\
-   🔍 Semantic search using vector embeddings\
-   🧠 Confidence-based routing (no blind AI answers)\
-   📊 Transparent output with sources

------------------------------------------------------------------------

## 🏗️ Tech Stack

-   Backend: FastAPI\
-   Frontend: Streamlit\
-   Vector DB: Pinecone\
-   LLM: Groq (LLaMA 3)\
-   Embeddings: Ollama (nomic-embed-text-v2-moe)

------------------------------------------------------------------------

## 📁 Project Structure

    rag-support-system/
    │
    ├── app/
    ├── data/
    ├── run_ingestion.py
    ├── streamlit_app.py
    ├── requirements.txt
    └── .env

------------------------------------------------------------------------

## ⚙️ Setup

### 1. Install dependencies

    pip install -r requirements.txt

### 2. Create .env file

    PINECONE_API_KEY=your_key
    GROQ_API_KEY=your_key

### 3. Start Ollama

    ollama serve
    ollama pull nomic-embed-text-v2-moe

------------------------------------------------------------------------

## ▶️ Run the Application

### Step 1: Ingest data

    python run_ingestion.py

### Step 2: Start backend

    uvicorn app.main:app --reload

### Step 3: Start frontend

    streamlit run streamlit_app.py

------------------------------------------------------------------------

## 🧠 How It Works

User Query → Embedding → Vector Search → Confidence Gate →
Grounded/Fallback → LLM Response

------------------------------------------------------------------------

## ⚠️ Notes

-   Run ingestion before querying\
-   Ensure .env is configured\
-   Adjust similarity threshold if needed

------------------------------------------------------------------------

## 👨‍💻 Author

Grounded RAG system for enterprise support use-cases
