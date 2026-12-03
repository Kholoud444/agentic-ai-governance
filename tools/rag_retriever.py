# ============================================================
# RAG RETRIEVAL TOOL
# Agentic AI Governance & Compliance System
# ============================================================

from pathlib import Path

import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction


# STEP 1 - Define vector database path

BASE_DIR = Path(__file__).resolve().parent.parent
VECTOR_DIR = BASE_DIR / "vector_store"

COLLECTION_NAME = "sdaia_ai_ethics"


# STEP 2 - Initialize RAG retriever

class RAGRetriever:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=str(VECTOR_DIR)
        )

        self.collection = self.client.get_collection(
            name=COLLECTION_NAME,
            embedding_function=DefaultEmbeddingFunction()
        )


    # STEP 3 - Semantic search

    def search(self, query, top_k=3):

        if not query.strip():
            raise ValueError("Search query cannot be empty.")

        count = self.collection.count()

        if count == 0:
            raise ValueError("Vector database is empty.")

        results = self.collection.query(
            query_texts=[query],
            n_results=min(top_k, count),
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        retrieved_chunks = []

        for index, document in enumerate(
            results["documents"][0]
        ):

            metadata = results["metadatas"][0][index]

            retrieved_chunks.append({
                "chunk_id": results["ids"][0][index],
                "text": document,
                "source": metadata["source"],
                "page": metadata["page"],
                "authority": metadata["authority"],
                "distance": results["distances"][0][index]
            })

        return retrieved_chunks


# STEP 4 - Test semantic retrieval

if __name__ == "__main__":

    retriever = RAGRetriever()

    query = (
        "Human oversight, fairness and bias "
        "in automated recruitment decisions."
    )

    print("Search Query:", query)

    results = retriever.search(query, top_k=3)

    print("Retrieved Chunks:", len(results))

    for index, result in enumerate(results, start=1):

        print(f"\n--- Result {index} ---")
        print("Chunk ID:", result["chunk_id"])
        print("Source:", result["source"])
        print("Page:", result["page"])
        print("Distance:", round(result["distance"], 4))
        print("Text:", result["text"])

    if not results:
        raise ValueError("No results retrieved.")

    print("\nSemantic Retrieval: SUCCESS")
