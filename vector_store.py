# vector_store.py

import faiss
import numpy as np


class VectorStore:

    def __init__(self):

        self.index = None
        self.chunks = []

    def add(self, chunks, embeddings):
        """
        Store embeddings in FAISS
        """

        self.chunks = chunks

        # Convert embeddings to float32
        embeddings = np.array(embeddings).astype("float32")

        # Get embedding dimension
        dimension = embeddings.shape[1]

        # Create FAISS index
        self.index = faiss.IndexFlatL2(dimension)

        # Add vectors
        self.index.add(embeddings)

    def search(self, query_embedding, top_k=2):
        """
        Search similar chunks
        """

        query_embedding = np.array([query_embedding]).astype("float32")

        # Search in FAISS
        distances, indices = self.index.search(query_embedding, top_k)

        results = []

        for i, idx in enumerate(indices[0]):

            results.append({
                "chunk": self.chunks[idx],
                "distance": distances[0][i]
            })

        return results