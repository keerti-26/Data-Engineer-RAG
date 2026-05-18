import json
from pathlib import Path
from rank_bm25 import BM25Okapi

CHUNKS_PATH =Path("data/processed/chunks.json")

def load_chunks():
    with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)

def tokenize(text):
    return text.lower().split()

def keyword_search(query, top_k=5):
    chunks = load_chunks()
    corpus = [tokenize(chunk["chunk_text"]) for chunk in chunks]
    
    bm25 = BM25Okapi(corpus)

    tokenized_query = tokenize(query)

    scores = bm25.get_scores(tokenized_query)

    ranked_results = sorted(
        zip(chunks, scores),
        key=lambda x: x[1],
        reverse=True
    )
    return ranked_results[:top_k]


if __name__ == "__main__":
    query = "CDC delta load"

    results = keyword_search(query)

    print(f"\nQuery: {query}\n")
    for i, (chunk, score) in enumerate(results):
        print(f"Result {i+1}")
        print("Document", chunk["file_name"])
        print("Chunk:", chunk["chunk_text"])
        print("BM25 Score:", score)