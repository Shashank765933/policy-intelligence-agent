from sentence_transformers import SentenceTransformer

# Lightweight, fast embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_texts(texts):
    """
    Generate vector embeddings for a list of texts
    """
    return model.encode(list(texts), show_progress_bar=True)