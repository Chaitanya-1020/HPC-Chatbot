from langchain_chroma import Chroma

from config import VECTOR_DB

from config import COLLECTION_NAME

from rag.embeddings import embeddings


def build_vector_store(documents):

    vectordb = Chroma.from_documents(

        documents=documents,

        embedding=embeddings,

        persist_directory=str(VECTOR_DB),

        collection_name=COLLECTION_NAME

    )

    return vectordb