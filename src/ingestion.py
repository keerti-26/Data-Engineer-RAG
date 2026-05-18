from pathlib import Path
import json

RAW_FILES_PATH = Path("data/raw")
PROCESSED_FILE_PATH = Path("data/processed/documents.json")

def read_markdown_files():
    documents=[]
    for file_path in RAW_FILES_PATH.glob("*.md"):
        text =file_path.read_text(encoding="utf-8")

        document ={
            "document_id":file_path.stem,
            "file_name":file_path.name,
            "text":text,
            "source_path":str(file_path)
        }
        documents.append(document)
    return documents
def save_processed_file(documents):
    with open(PROCESSED_FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(documents, file, indent=4)

if __name__=="__main__":
    documents = read_markdown_files()
    save_processed_file(documents)

    print(f"Successfully ingested {len(documents)} markdown files")