def route_query(query: str) -> str:
    """
    Decide which tool to use based on query intent
    """
    q = query.lower()

    if "sentiment" in q or "feel" in q:
        return "sentiment"
    elif "topic" in q or "talking" in q:
        return "topics"
    else:
        return "rag"