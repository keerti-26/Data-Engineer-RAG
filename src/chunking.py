import json
from pathlib import Path

INPUT_PATH = Path("data/processed/documents.json")
OUTPUT_PATH = Path("data/processed/chunks.json")

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

def chunk_text(text, chunk_size, chunk_overlap):
    chunks = []

    start = 0
    while start< len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - chunk_overlap
    return chunks



def create_chunks(documents):
    all_chunks=[]
    for document in documents:
        text_chunks = chunk_text(
            document["text"],
            CHUNK_SIZE,
            CHUNK_OVERLAP
        )
        
        for index, chunk in enumerate(text_chunks):
            chunk_record={
                "chunk_id":f"{document["document_id"]}_{index}",
                "document_id": document["document_id"],
                "file_name": document["file_name"],
                "chunk_index": index,
                "chunk_text": chunk,
                "source_path": document["source_path"]
            }
            all_chunks.append(chunk_record)
    return all_chunks

def main():
    with open(INPUT_PATH, "r", encoding = "utf-8") as file:
        documents = json.load(file)
    chunks = create_chunks(documents)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(chunks, file, indent=4)
    
    print(f"Created {len(chunks)} chunks")

if __name__=="__main__":
    main()