

from sentence_transformers import SentenceTransformer
import numpy as np



_model = None


def get_model() -> SentenceTransformer:
    """
    Return the loaded Sentence Transformer model.
    Uses a module-level singleton so we only load it once per session.
    """
    global _model
    if _model is None:
       
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def embed_texts(texts: list[str]) -> np.ndarray:
    """
    Convert a list of text strings into a 2D numpy array of embeddings.

    Parameters
    ----------
    texts : list[str]
        List of strings to embed.  Can be chunks or queries.

    Returns
    -------
    np.ndarray
        Shape: (len(texts), embedding_dim) — typically (N, 384).
        Each row is the embedding vector for texts[i].
    """
    if not texts:
        raise ValueError("Cannot embed an empty list of texts.")

    model = get_model()
   
    embeddings = model.encode(texts, show_progress_bar=False)
    return np.array(embeddings, dtype=np.float32)


def embed_query(query: str) -> np.ndarray:
    """
    Embed a single query string and return its vector.

    Parameters
    ----------
    query : str
        The user's question or search query.

    Returns
    -------
    np.ndarray
        Shape: (1, embedding_dim) — ready to pass to FAISS search.
    """
    return embed_texts([query])
