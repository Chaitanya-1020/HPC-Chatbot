"""
Hybrid Retriever
"""

from rag.retriever import retriever

from preprocessing.services.entity_extractor import EntityExtractor


extractor = EntityExtractor()


class HybridRetriever:

    def retrieve(self, question):

        docs = retriever.invoke(question)

        systems = extractor.extract(question)

        # No system detected
        if len(systems) == 0:

            return docs

        filtered = []

        for doc in docs:

            metadata = doc.metadata

            name = metadata.get(

                "system_name",

                ""

            )

            if any(

                s.lower() in name.lower()

                for s in systems

            ):

                filtered.append(doc)

        if len(filtered) > 0:

            return filtered

        return docs