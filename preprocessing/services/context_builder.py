class ContextBuilder:

    @staticmethod
    def build(docs, max_docs=3):

        latest = {}

        for doc in docs:

            name = doc.metadata.get("system_name", "Unknown")

            try:
                year = int(doc.metadata.get("year", 0))
            except Exception:
                year = 0

            # Keep only the newest document for each system
            if (
                name not in latest
                or year > latest[name]["year"]
            ):
                latest[name] = {
                    "year": year,
                    "doc": doc
                }

        selected = sorted(
            latest.values(),
            key=lambda x: x["year"],
            reverse=True
        )[:max_docs]

        contexts = []
        sources = []
        filtered_docs = []

        for item in selected:

            doc = item["doc"]

            contexts.append(doc.page_content)

            filtered_docs.append(doc)

            sources.append(
                doc.metadata.get(
                    "system_name",
                    "Unknown"
                )
            )

        return (
            "\n\n".join(contexts),
            sources,
            filtered_docs
        )