from langchain_chroma import Chroma

from rag.embeddings import embeddings

from config import VECTOR_DB

from config import COLLECTION_NAME


vectordb = Chroma(

    persist_directory=str(VECTOR_DB),

    embedding_function=embeddings,

    collection_name=COLLECTION_NAME

)


retriever = vectordb.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 8,
        "fetch_k": 40,
        "lambda_mult": 0.65
    }
)