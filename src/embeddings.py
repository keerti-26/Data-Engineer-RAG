from pathlib import Path
import json

import chromadb
from sentence_transformers import SentenceTransformer


CHUNK_INPUT = Path("data/processed/chunks.json")
CHROMA_PATH = "data/vector_store"
COLLECTION_NAME = "data_engineering_knowledge_base"

model =SentenceTransformer("all-MiniLM-L6-v2")

def load_chunks():
    with open(CHUNK_INPUT, "r", encoding="utf-8") as file:
        return json.load(file)
    
def create_vector_store(chunks):
    

    chroma_client = chromadb.PersistentClient(path = CHROMA_PATH)

    collection = chroma_client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    for chunk in chunks:
        embedding = model.encode(chunk['chunk_text']).tolist()

        collection.add(
            ids=[chunk["chunk_id"]],
            embeddings=[embedding],
            documents=[chunk["chunk_text"]],
            metadatas=[{
                "document_id":chunk["document_id"],
                "file_name":chunk["file_name"],
                "chunk_index":chunk["chunk_index"],
                "source_path": chunk["source_path"]
            }]
        )
    print(f"Stored {len(chunks)} on ChromaDB")

    
if __name__ =="__main__":
    chunks = load_chunks()
    create_vector_store(chunks)

