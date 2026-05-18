import json
import chromadb
from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi

CHROMADB_PATH = "data/vector_store"
COLLECTION_NAME = "data_engineering_knowledge_base"
CHUNKS_PATH = "data/processed/chunks.json"

_embed_model = SentenceTransformer("all-MiniLM-L6-v2")
_chroma_client = chromadb.PersistentClient(path=CHROMADB_PATH)

_chunks = None
_bm25 = None

def _get_bm25():
   global _chunks, _bm25
   if _bm25 is None:
      with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
         _chunks = json.load(file)
      corpus = [tokenize(chunk["chunk_text"]) for chunk in _chunks]
      _bm25 = BM25Okapi(corpus)
   return _chunks, _bm25

def tokenize(text):
   return text.lower().split()




def keyword_search(query,  top_k=10):
   chunks, bm25 = _get_bm25()
   user_query = tokenize(query)

   score = bm25.get_scores(user_query)

   results = []
   for chunk, score in zip(chunks, score):
      results.append(
         {
            "chunk_id":chunk["chunk_id"],
            "chunk_text":chunk["chunk_text"],
            "file_name":chunk["file_name"],
            "source_path":chunk["source_path"],
            "keyword_score":float(score)
         }
      )
   ranked_scores = sorted(
      results,
      key = lambda x:x["keyword_score"],
      reverse=True
   )
#    print(ranked_scores[:top_k])
   return ranked_scores[:top_k]




def semantic_search(query, top_k=10):
    collection = _chroma_client.get_collection(name=COLLECTION_NAME)
    query_embedding = _embed_model.encode(query).tolist()
    result = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include =['documents', 'metadatas', 'distances']
    )
    # print(result)
    semantic_results = []
    for i in range(len(result["documents"][0])):
       metadata = result["metadatas"][0][i]
    #    print(metadata)
       distance = result["distances"][0][i]
    #    print(distance)

       semantic_score = 1/(1+distance)

       semantic_results.append({
          "chunk_id":metadata.get("chunk_id", f"{metadata["document_id"]}_{metadata["chunk_index"]}"),
          "chunk_text": result["documents"][0][i],
          "file_name": metadata["file_name"],
          "source_path":metadata["source_path"],
          "semantic_score":float(semantic_score),
          "distance": float(distance)
       })
    #    print(f"Semantic Results, {semantic_results}")
    return semantic_results

def normalize_scores(score_dict):
   if not score_dict:
      return {}
   
   max_score = max(score_dict.values())
   min_score = min(score_dict.values())

   if max_score == min_score:
      return {key:1.0 for key in score_dict}
   
   return{
      key: (value - min_score)/(max_score-min_score)
      for key, value in score_dict.items()
   }
   


def hybrid_search(query, top_k=5):
   keyword_results = keyword_search(query)
   semantic_results = semantic_search(query)

   keyword_scores = {
      result["chunk_id"]:result["keyword_score"]
      for result in keyword_results
   }
   semantic_scores = {
      result["chunk_id"]: result["semantic_score"]
      for result in semantic_results
   }
   normalized_keyword_score = normalize_scores(keyword_scores)
   normalized_semantic_score = normalize_scores(semantic_scores)
#    print(normalized_keyword_score)
#    print("==========================================")
   # print(normalized_semantic_score)
   combined_results={}

   for result in keyword_results:
      chunk_id = result["chunk_id"]
      combined_results[chunk_id] = {
         "chunk_id":chunk_id,
         "chunk_text":result["chunk_text"],
         "file_name": result["file_name"],
         "source_path": result["source_path"],
         "keyword_score":normalized_keyword_score.get(chunk_id, 0),
         "semantic_score":normalized_semantic_score.get(chunk_id, 0)
      }
#    print(combined_results)

   for result in semantic_results:
      chunk_id = result["chunk_id"]
      if chunk_id not in combined_results:
          combined_results[chunk_id] = {
         "chunk_id":chunk_id,
         "chunk_text":result["chunk_text"],
         "file_name": result["file_name"],
         "source_path": result["source_path"],
         "keyword_score":normalized_keyword_score.get(chunk_id, 0),
         "semantic_score":normalized_semantic_score.get(chunk_id, 0)
      }
      else:
         combined_results[chunk_id]["semantic_score"] = normalized_semantic_score.get(chunk_id,0)
   final_result = []
   for result in combined_results.values():
      result["hybrid_score"] = 0.6 * result["semantic_score"] + 0.4 * result["keyword_score"]

      final_result.append(result)
   final_result = sorted(
      final_result,
      key = lambda x:x["hybrid_score"],
      reverse=True
   )
#    print(final_result[:top_k])
   return final_result[:top_k]
      




if __name__ == "__main__":
    query = "What is CDC"
    results = hybrid_search(query)

    for i, result in enumerate(results):
       print(f"Result: {i+1}")
       print(f"Document: {result["file_name"]}")
       print(f"Hybrid Score: {result["hybrid_score"]}"),
       print(f"Semantic Score: {result["semantic_score"]}")
       print(f"Keyword Search: {result["keyword_score"]}")
       print(f"Chunk: {result["chunk_text"]}")
       print("================================================")


    
    


    



