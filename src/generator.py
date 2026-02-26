class SimpleGenerator:
    def __init__(self):
        pass

    def generate(self, query, retrieved_docs):
        """
        Simulates LLM generation by grounding answer in retrieved docs.
        """
        context = " ".join(retrieved_docs)

        # Simulated response logic
        if "hallucination" in query.lower():
            return f"To reduce hallucinations, organizations should focus on monitoring AI systems and implementing governance controls. Context: {context}"
        else:
            return f"Based on available information: {context}"