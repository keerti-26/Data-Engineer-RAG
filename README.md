# Hybrid RAG Pipeline for Data Engineering Knowledge Base

An end-to-end Hybrid Retrieval-Augmented Generation (RAG) pipeline that combines semantic vector search and BM25 keyword search to answer data engineering questions using grounded context from custom knowledge documents.
<img width="1313" height="643" alt="image" src="https://github.com/user-attachments/assets/e96b5986-1aa7-472a-8369-16c66d337009" />


---

# Project Overview

This project demonstrates how to build a production-style Hybrid RAG system from scratch using:

- Semantic Search (Vector Embeddings)
- BM25 Keyword Search
- Hybrid Retrieval
- Local LLM Inference using Ollama
- Streamlit UI
- ChromaDB Vector Store

The system allows users to ask questions about data engineering concepts such as:

- CDC vs Incremental Load
- Medallion Architecture
- Slowly Changing Dimensions
- Spark Optimization
- Dimensional Modeling

The assistant retrieves the most relevant chunks from the knowledge base and generates grounded responses using a local LLM.

---

# Architecture

```text
Markdown Files
      ↓
Ingestion Pipeline
      ↓
Structured JSON Documents
      ↓
Chunking Pipeline
      ↓
Embeddings Generation
      ↓
ChromaDB Vector Store
      ↓
BM25 Keyword Search
      ↓
Hybrid Retrieval
      ↓
Ollama Local LLM
      ↓
Streamlit UI
```

---

# Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| Vector Database | ChromaDB |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Keyword Search | BM25 |
| Local LLM | Ollama |
| LLM Model | Phi-3 / Llama 3.2 |
| UI | Streamlit |

---

# Features

- Markdown document ingestion
- Recursive document chunking
- Embedding generation
- Semantic vector search
- BM25 keyword retrieval
- Hybrid retrieval scoring
- Citation-aware RAG answers
- Local LLM inference
- Streamlit-based UI
- Performance timing metrics

---

# Project Structure

```text
data-engineering-rag/
│
├── app.py
├── README.md
├── requirements.txt
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── vector_store/
│
├── src/
│   ├── ingestion.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── semantic_search.py
│   ├── keyword_search.py
│   ├── hybrid_retriever.py
│   ├── rag_chain.py
│   └── check_vector_store.py
```

---

# How Hybrid Retrieval Works

The system combines:

## Semantic Search

Uses vector embeddings and cosine similarity to retrieve semantically similar chunks.

Example:

```text
How do I capture changed records?
```

can retrieve CDC-related documents even if the exact keyword is absent.

---

## BM25 Keyword Search

Uses exact keyword matching for highly technical queries.

Example:

```text
CDC
SCD Type 2
MERGE INTO
```

---

## Hybrid Retrieval

Final ranking combines both retrieval strategies:

```python
hybrid_score =
    0.6 * semantic_score +
    0.4 * keyword_score
```

This improves retrieval quality for both conceptual and exact-match queries.

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <your_repo_url>
cd data-engineering-rag
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Ollama Setup

Install Ollama:

https://ollama.com

Pull a model:

```bash
ollama pull phi3
```

Run model locally:

```bash
ollama run phi3
```

Ollama will run on:

```text
http://localhost:11434
```

---

# Run the Pipeline

## Step 1 — Ingestion

```bash
python src/ingestion.py
```

---

## Step 2 — Chunking

```bash
python src/chunking.py
```

---

## Step 3 — Embeddings Generation

```bash
python src/embeddings.py
```

---

## Step 4 — Run Streamlit App

```bash
streamlit run app.py
```

---

# Example Questions

```text
What is CDC?
What is the difference between CDC and incremental load?
Explain medallion architecture.
How does SCD Type 2 work?
How can Spark joins be optimized?
```

---

# Performance Optimization

The following optimizations were implemented:

- Global embedding model loading
- Persistent ChromaDB client
- Cached BM25 index
- Reduced retrieval top_k
- Context truncation
- Local LLM inference optimization

---


# Key Learnings

This project demonstrates:

- Retrieval-Augmented Generation (RAG)
- Hybrid Search Architecture
- Vector Databases
- Embeddings and Semantic Search
- ANN Retrieval Concepts
- LLM Prompt Engineering
- Local LLM Inference
- AI-native Data Engineering

---

# Author

Keerti Ojha

Data Engineer | AI Engineering Enthusiast
```
