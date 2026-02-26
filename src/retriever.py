import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


class SimpleRetriever:
    def __init__(self, documents):
        """
        documents: list of text documents
        """
        self.documents = documents
        self.embeddings = self._embed_documents(documents)

    def _embed_documents(self, docs):
        """
        Simple embedding using basic numeric hashing.
        (In production, this would use OpenAI / HuggingFace embeddings)
        """
        return np.array([self._text_to_vector(doc) for doc in docs])

    def _text_to_vector(self, text):
        """
        Convert text into numeric vector representation.
        """
        vector = np.zeros(100)
        for word in text.lower().split():
            index = hash(word) % 100
            vector[index] += 1
        return vector

    def retrieve(self, query, top_k=2):
        query_vector = self._text_to_vector(query).reshape(1, -1)
        similarities = cosine_similarity(query_vector, self.embeddings)[0]
        top_indices = similarities.argsort()[-top_k:][::-1]
        return [self.documents[i] for i in top_indices]