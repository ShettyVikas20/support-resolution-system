import streamlit as st
import requests

st.set_page_config(page_title="AI Support Assistant", layout="wide")

# 🎯 Custom CSS (modern UI)
st.markdown("""
<style>
.main {
    background-color: #0e1117;
    color: white;
}
.card {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 15px;
}
.success {
    color: #00ffae;
    font-weight: bold;
}
.warning {
    color: #ffcc00;
    font-weight: bold;
}
.source-box {
    background-color: #111;
    padding: 10px;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# 🎯 Header
st.title("🤖 AI Support Resolution System")
st.caption("Grounded RAG | ServiceNow-style AI Assistant")

# 🎯 Layout
col1, col2 = st.columns([2, 1])

with col1:
    query = st.text_input("🔍 Ask your issue:", placeholder="e.g. laptop is very slow")

    if st.button("🚀 Resolve Issue"):
        if query:
            with st.spinner("Thinking..."):
                res = requests.post(
                    "http://localhost:8000/ask",
                    params={"query": query}
                ).json()

            label = res["label"]
            answer = res["answer"]
            sources = res["sources"]

            # 🎯 Response Card
            st.markdown('<div class="card">', unsafe_allow_html=True)

            if "Grounded" in label:
                st.markdown(f"<p class='success'>✅ Grounded Answer</p>", unsafe_allow_html=True)
            else:
                st.markdown(f"<p class='warning'>⚠️ Suggested Answer</p>", unsafe_allow_html=True)

            st.write(answer)

            st.markdown('</div>', unsafe_allow_html=True)

            # 🎯 Sources
            st.subheader("📚 Sources")
            st.markdown('<div class="source-box">', unsafe_allow_html=True)

            unique_sources = list(set(sources))
            for s in unique_sources:
                st.write(f"🔹 {s}")

            st.markdown('</div>', unsafe_allow_html=True)

            # 🎯 Debug Panel
            with st.expander("🔍 Why this answer? (Debug Info)"):
                st.write("Retrieved from vector DB → confidence gate → response generated")
                st.write("Mode:", label)

with col2:
    st.subheader("⚙️ System Flow")

    st.markdown("""
    1️⃣ User Query  
    ↓  
    2️⃣ Embedding (Ollama)  
    ↓  
    3️⃣ Vector Search (Pinecone)  
    ↓  
    4️⃣ Confidence Gate  
    ↓  
    ✅ Grounded OR ⚠️ Fallback  
    ↓  
    5️⃣ LLM Response (Groq)
    """)

    st.subheader("📊 Tips")
    st.info("""
    - ✅ Green = From real incidents/KB  
    - ⚠️ Yellow = AI suggestion  
    - More data = better answers  
    """)
