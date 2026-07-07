from rag.retriever import retriever

query="Which country has the fastest supercomputer?"

docs = retriever.invoke(query)

for d in docs:

    print("="*80)

    print(d.page_content)