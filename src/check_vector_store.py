import chromadb

CHROMA_PATH="data/vector_store"
COLLECTION_NAME = "data_engineering_knowledge_base"

def check_vector_store():
    chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)

    collection = chroma_client.get_collection(
        name = COLLECTION_NAME
    )

    results = collection.get(
        include=["documents", "metadatas", "embeddings"]
    )
    print("Total Chunks")
    print(results["ids"])

    print("\n First Record \n")
    print(results["ids"][0])
    
    print("\n First metadata \n")
    print(results["metadatas"][0])

    print("\nEMBEDDING VECTOR LENGTH:")
    print(results["embeddings"][0])

if __name__ =="__main__":
    check_vector_store()

