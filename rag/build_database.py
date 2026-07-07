print("=== BUILD_DATABASE STARTED ===")

import os
print(__file__)
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
from rag.loader import load_documents

from rag.chunking import chunk_documents

from rag.vector_store import build_vector_store


print("Loading documents...")

documents = load_documents()

print(f"Loaded {len(documents)} documents")


print("Chunking...")

chunks = chunk_documents(documents)

print(len(chunks))


print("Building ChromaDB...")

build_vector_store(chunks)

print("Done.")
# print("START")

# from rag.loader import load_documents
# print("loader imported")

# from rag.chunking import chunk_documents
# print("chunking imported")

# from rag.vector_store import build_vector_store
# print("vector_store imported")

# print("END IMPORTS")