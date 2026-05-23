
import faiss
import numpy as np
from src.embeddings import embed_texts, embed_query


class VectorStore:
    """
    A simple wrapper around a FAISS flat index that also stores the original
    text chunks so we can retrieve them by index.
    """

    def __init__(self):
        self.index = None          # FAISS index object
        self.chunks: list[str] = []  # parallel list of text chunks

   

    def build(self, chunks: list[str]) -> None:
        """
        Embed all chunks and add them to a new FAISS index.

        Parameters
        ----------
        chunks : list[str]
            The text chunks to store.  Must be non-empty.
        """
        if not chunks:
            raise ValueError("Cannot build an index from an empty chunk list.")

        self.chunks = chunks

        # 1. Convert chunks to embedding vectors: shape (N, 384)
        embeddings = embed_texts(chunks)

        # 2. Create a flat L2 index with the correct dimension
        dimension = embeddings.shape[1]               # 384 for MiniLM
        self.index = faiss.IndexFlatL2(dimension)

        # 3. Add all vectors to the index at once
        self.index.add(embeddings)

    

    def search(self, query: str, top_k: int = 4) -> list[str]:
        """
        Find the top_k text chunks most semantically similar to `query`.

        Parameters
        ----------
        query : str
            The user's question.
        top_k : int
            Number of chunks to retrieve (default 4).

        Returns
        -------
        list[str]
            The top_k most relevant chunks, ordered from most to least similar.
        """
        if self.index is None:
            raise RuntimeError("Index not built yet.  Call build() first.")

       
        query_vector = embed_query(query)

        
        top_k = min(top_k, len(self.chunks))    # can't retrieve more than we have
        distances, indices = self.index.search(query_vector, top_k)

        
        results = []
        for idx in indices[0]:
            if idx != -1:                       # FAISS uses -1 for "not found"
                results.append(self.chunks[idx])

        return results

    

    def is_ready(self) -> bool:
        """Return True if the index has been built and is ready to search."""
        return self.index is not None and len(self.chunks) > 0

    def chunk_count(self) -> int:
        """Return the number of chunks stored in the index."""
        return len(self.chunks)
