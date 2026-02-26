import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


class RAGEvaluator:
    def __init__(self):
        pass

    def _text_to_vector(self, text):
        """
        Same lightweight embedding logic for evaluation consistency.
        """
        vector = np.zeros(100)
        for word in text.lower().split():
            index = hash(word) % 100
            vector[index] += 1
        return vector

    def grounding_score(self, answer, retrieved_docs):
        """
        Measures how well the answer aligns with retrieved context.
        """
        answer_vec = self._text_to_vector(answer).reshape(1, -1)
        context_vec = self._text_to_vector(" ".join(retrieved_docs)).reshape(1, -1)

        score = cosine_similarity(answer_vec, context_vec)[0][0]
        return round(float(score), 4)

    def hallucination_risk(self, answer, retrieved_docs):
        """
        Simple heuristic:
        If answer similarity to context is low → higher hallucination risk.
        """
        score = self.grounding_score(answer, retrieved_docs)

        if score > 0.75:
            return "Low"
        elif score > 0.5:
            return "Medium"
        else:
            return "High"