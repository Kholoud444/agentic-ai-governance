# ============================================================
# BUILD VECTOR STORE
# Agentic AI Governance & Compliance System
# ============================================================

from pathlib import Path

import pymupdf
import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction


# STEP 1 - Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent

PDF_PATH = (
    BASE_DIR / "references" /
    "sdaia_ai_ethics_principles.pdf"
)

VECTOR_DIR = BASE_DIR / "vector_store"

COLLECTION_NAME = "sdaia_ai_ethics"

CHUNK_SIZE = 150
CHUNK_OVERLAP = 30


# STEP 2 - Split text into overlapping chunks

def split_text(text):

    words = text.split()
    chunks = []

    step = CHUNK_SIZE - CHUNK_OVERLAP

    for start in range(0, len(words), step):

        chunk = " ".join(
            words[start:start + CHUNK_SIZE]
        )

        if chunk.strip():
            chunks.append(chunk)

        if start + CHUNK_SIZE >= len(words):
            break

    return chunks


# STEP 3 - Extract PDF text and metadata

def extract_documents():

    documents = []
    metadatas = []
    ids = []

    with pymupdf.open(str(PDF_PATH)) as pdf:

        print(f"PDF Pages: {len(pdf)}")

        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text()

            if not text.strip():
                print(f"[WARNING] No text on page {page_number}")
                continue

            chunks = split_text(text)

            for index, chunk in enumerate(chunks, start=1):

                documents.append(chunk)

                metadatas.append({
                    "source": PDF_PATH.name,
                    "page": page_number,
                    "chunk": index,
                    "authority": "SDAIA"
                })

                ids.append(
                    f"sdaia_p{page_number}_c{index}"
                )

    return documents, metadatas, ids


# STEP 4 - Build the vector database

def build_vector_store():

    documents, metadatas, ids = extract_documents()

    if not documents:
        raise ValueError("No text extracted from PDF.")

    print(f"Text Chunks: {len(documents)}")

    client = chromadb.PersistentClient(
        path=str(VECTOR_DIR)
    )

    embedding_function = DefaultEmbeddingFunction()

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=embedding_function
    )

    print("Generating embeddings...")

    collection.upsert(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )

    print(f"Stored Chunks: {collection.count()}")
    print("Embedding Model: all-MiniLM-L6-v2")
    print("Vector Database: ChromaDB")
    print("\nVector Store Build: SUCCESS")


# STEP 5 - Execute

if __name__ == "__main__":
    build_vector_store()
