from pathlib import Path

# ---------------- Paths ----------------

PROJECT_ROOT = Path(__file__).parent

DATA = PROJECT_ROOT / "Data"

RAW_DATA = DATA / "raw"

CLEAN_DATA = DATA / "cleaned"

VECTOR_DB = DATA / "vector_db"

VECTOR_DB.mkdir(exist_ok=True)

# --------------- Models ----------------

EMBEDDING_MODEL = "text-embedding-3-small"

CHAT_MODEL = "gpt-4.1"

# --------------- Chunking --------------

CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200

# --------------- Retrieval -------------

TOP_K = 5

COLLECTION_NAME = "hpc_chatbot"
ACTIVE_TOP500_YEAR = 2024
ACTIVE_TOP500_MONTH = 11