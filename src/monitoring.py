import time


class Monitoring:
    def __init__(self):
        self.start_time = None
        self.end_time = None

    def start_timer(self):
        self.start_time = time.time()

    def end_timer(self):
        self.end_time = time.time()

    def latency(self):
        if self.start_time and self.end_time:
            return round(self.end_time - self.start_time, 4)
        return None

    def confidence_score(self, grounding_score):
        """
        Simple mapping of grounding score to confidence.
        """
        return round(grounding_score * 100, 2)

    def estimate_roi(self, hallucination_risk):
        """
        Simulated business impact model.
        Lower hallucination risk → higher ROI.
        """
        if hallucination_risk == "Low":
            return "High Operational Efficiency"
        elif hallucination_risk == "Medium":
            return "Moderate Operational Risk"
        else:
            return "High Risk – Requires Review"