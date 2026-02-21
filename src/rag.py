def retrieve(query_embedding, index, texts, k=3):
    """
    Retrieve top-k most similar texts
    """
    distances, indices = index.search(query_embedding, k)
    return [texts[i] for i in indices[0]]