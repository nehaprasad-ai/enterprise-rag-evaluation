class Guardrails:
    def __init__(self):
        self.blocked_phrases = [
            "ignore previous instructions",
            "bypass system",
            "override policy",
            "reveal hidden data"
        ]

    def check_prompt_injection(self, query):
        """
        Detects basic prompt injection patterns.
        """
        query_lower = query.lower()
        for phrase in self.blocked_phrases:
            if phrase in query_lower:
                return True
        return False

    def enforce(self, query, generated_answer):
        """
        Applies guardrails before returning final answer.
        """
        if self.check_prompt_injection(query):
            return "⚠️ Query blocked due to potential prompt injection attempt."

        return generated_answer