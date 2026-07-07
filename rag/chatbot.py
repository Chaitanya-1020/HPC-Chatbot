from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

from langchain_ollama import ChatOllama

from langchain_core.prompts import ChatPromptTemplate

from rag.retriever import retriever

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)

prompt = ChatPromptTemplate.from_template(
"""
You are an HPC expert working for C-DAC Pune.

Answer ONLY using the retrieved context.

If the answer is not present in the context,
say

"I don't have enough information."

Context

{context}

Question

{question}

Answer
"""
)


def ask(question):

    docs = retriever.invoke(question)

    print("\n========== RETRIEVED DOCUMENTS ==========\n")

    for i, doc in enumerate(docs):

        print(f"Document {i+1}")

        print(doc.metadata)

        print()

        print(doc.page_content[:600])

    print("\n" + "=" * 80)

    context = "\n\n".join(

        doc.page_content

        for doc in docs

    )

    chain = prompt | llm

    response = chain.invoke({

        "context": context,

        "question": question

    })

    return response.content