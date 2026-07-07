from enum import Enum

class QueryType(Enum):
    STRUCTURED = "structured"
    SEMANTIC = "semantic"
    ANALYTICS = "analytics"


class QueryRouter:

    STRUCTURED = [
        "rank",
        "ranking",
        "top",
        "fastest",
        "highest",
        "lowest",
        "show",
        "list",
        "count",
        "how many"
    ]

    ANALYTICS = [
        "average",
        "mean",
        "trend",
        "distribution",
        "growth",
        "statistics",
        "total"
    ]

    def classify(self, question: str):

        q = question.lower()

        if any(k in q for k in self.STRUCTURED):
            return QueryType.STRUCTURED

        if any(k in q for k in self.ANALYTICS):
            return QueryType.ANALYTICS

        return QueryType.SEMANTIC