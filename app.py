import streamlit as st
from src.rag_chain import generate_answer

@st.cache_resource
def load_rag_model():
    from src.rag_chain import generate_answer
    return generate_answer

st.set_page_config(
    page_title="Data Engineering RAG Assistant",
    page_icon="🔎",
    layout="wide"
)

st.title("Data Engineering Knowledge Base Assistant")

st.write(
     "Ask questions about CDC, incremental load, medallion architecture, "
    "dimensional modeling, Spark optimization, and other data engineering topics."
)

question = st.text_input(
    "Ask a question:",
    placeholder = "Eg: What is the difference between Incremental Load and CDC?"
)

top_k = st.slider(
    "No of chunks to retrieve",
    min_value = 1,
    max_value = 10,
    value = 5
)

if st.button("Generate Answer"):
    if not question:
        st.warning("Please enter a question")
    else:
        with st.spinner("Retrieving relevant chunks and generating answer ......"):
           generate_answer = load_rag_model()
           result = generate_answer(question)
        
        st.subheader("Answer")
        st.write(result["answer"])
        st.subheader("Retrieved Sources")

        for i, chunk in enumerate(result["chunks"]):
            st.write("Chunk ID", chunk["chunk_id"])
        

