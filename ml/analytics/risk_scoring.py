import logging

logger = logging.getLogger("urbanflow.ml.risk")

class RiskScorer:
    def __init__(self):
        logger.info("RiskScorer initialized")

    @staticmethod
    def calculate_risk(
        speed_score: float, 
        lane_change_score: float, 
        violation_score: float, 
        congestion_score: float
    ) -> float:
        """
        Risk Score = (0.3 * Speed Score) + (0.3 * Lane Change Score) + (0.2 * Violation Score) + (0.2 * Congestion Score)
        """
        score = (0.3 * speed_score) + (0.3 * lane_change_score) + (0.2 * violation_score) + (0.2 * congestion_score)
        return round(score, 2)
