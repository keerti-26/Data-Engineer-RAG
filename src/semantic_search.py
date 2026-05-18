import chromadb
from sentence_transformers import SentenceTransformer

CHROMA_PATH = "data/vector_store"
COLLECTION_NAME = "data_engineering_knowledge_base"

def semantic_search(query, top_k=5):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)

    collection = chroma_client.get_collection(
        name = COLLECTION_NAME
    )
    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )
    return results

if __name__ == "__main__":
    query = "What is CDC?"
    results = semantic_search(query)

    for i in range(len(results["documents"][0])):
        print(f"Result {i+1}")
        print(f"Documents:", results["metadatas"][0][i]["file_name"])
        print("Chunk:", results["documents"][0][i])
        print("Cosine Distance:", results["distances"][0][i])
        print("Cosine Similarity:", 1 - results["distances"][0][i])
        # print("-")