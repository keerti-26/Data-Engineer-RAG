import requests
from src.hybrid_search import hybrid_search
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "phi3"

def format_context(results):
    context_block = []
    for i, result in enumerate(results):
        block = f"""
    Source {i}
    File: {result["file_name"]}
    Chunk ID: {result["chunk_id"]}
    Content: {result["chunk_text"]}
"""
        context_block.append(block)
    # print(context_block)
    return context_block

def build_prompt(question, context):
    return f"""
    You are a Data Engineering Knowledge Base Assistant
    Rules:
- Answer ONLY using the provided context.
- Do NOT add outside knowledge.
- Do NOT explain beyond what is asked.
- Keep the answer under 6 sentences.
- If the answer is not in the context, say:
  "I do not have enough information in the knowledge base."
- End with source file names.
    context: {context}
    question: {question}
    answer:
"""


def generate_answer(question):
    start = time.time()

    t1 = time.time()
    results = hybrid_search(question)
    print("Retrieval time:", round(time.time() - t1, 2), "seconds")
    t2 = time.time()
    context = format_context(results)
    prompt = build_prompt(question, context)
    print("Prompt build time:", round(time.time() - t2, 2), "seconds")
    t3 = time.time()
    response = requests.post(
        OLLAMA_URL,
        json={
            "model":MODEL_NAME,
            "prompt":prompt,
            "stream": False
        }
    )
    print("LLM time:", round(time.time() - t3, 2), "seconds")

    print("Total time:", round(time.time() - start, 2), "seconds")
    response.raise_for_status()
    answer = response.json()["response"]

    sources = [{
        "chunk_id":result["chunk_id"],
        "file_name":result["file_name"],
        "hybrid_score":result["hybrid_score"]
    }
    for result in results
    ]

    return {
        "question":question,
        "answer":answer,
        "sources":sources,
        "chunks":results
    }

if __name__ == "__main__":
    question = "What is CDC?"

    result = generate_answer(question)

    print("\nQUESTION:")
    print(result["question"])

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")
    for source in result["sources"]:
        print(source)

    