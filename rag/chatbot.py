from dotenv import load_dotenv
load_dotenv()

import time

from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

from rag.prompt import PROMPT

from preprocessing.services.query_router import QueryRouter, QueryType
from preprocessing.services.structured_search import StructuredSearch

from preprocessing.services.context_builder import ContextBuilder
from preprocessing.services.hybrid_retriever import HybridRetriever
# ---------------------------------------------------------
# Choose LLM
# ---------------------------------------------------------

# ==========================================================
# CONFIG
# ==========================================================

USE_OPENAI = False

if USE_OPENAI:

    llm = ChatOpenAI(

        model="gpt-4.1",

        temperature=0

    )

else:

    llm = ChatOllama(

        model="qwen2.5:3b",

        temperature=0

    )

router = QueryRouter()

structured = StructuredSearch()

hybrid = HybridRetriever()

chain = PROMPT | llm


# ---------------------------------------------------------
# Hybrid Chat
# ---------------------------------------------------------

def ask(question: str):

    overall_start = time.perf_counter()

    query_type = router.classify(question)

    retrieved_docs = []

    sources = []

    context = ""

    # ======================================================
    # STRUCTURED SEARCH
    # ======================================================
    if query_type == QueryType.STRUCTURED:

        if "fastest" in question.lower():

            result = structured.fastest_supercomputer()

            context = result

        sources = ["TOP500 Statistics"]

        retrieved_docs = [
            {
                "content": result,
                "metadata": {
                    "source": "TOP500 Statistics"
                }
            }
        ]

    # ======================================================
    # SEMANTIC SEARCH
    # ======================================================

    else:

        docs = hybrid.retrieve(question)

        context, sources, docs = ContextBuilder.build(docs)

        retrieved_docs = []

        for doc in docs:

            retrieved_docs.append({

                "content": doc.page_content,

                "metadata": doc.metadata

            })

    # ======================================================
    # LLM
    # ======================================================

    llm_start = time.perf_counter()

    response = chain.invoke({

        "context": context,

        "question": question

    })

    llm_time = round(

        time.perf_counter() - llm_start,

        3

    )

    total_time = round(

        time.perf_counter() - overall_start,

        3

    )

    # ======================================================
    # RETURN
    # ======================================================

    return {

        "answer": response.content,

        "query_type": query_type.value,

        "sources": sources,

        "retrieved_docs": retrieved_docs,

        "metrics": {

            "retrieval_time": total_time - llm_time,

            "llm_time": llm_time,

            "total_time": total_time,

            "documents": len(retrieved_docs)

        }

    }