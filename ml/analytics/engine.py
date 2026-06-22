from ..detection.yolov8_detector import YOLOv8Detector
from ..tracking.tracker import ByteTrackerWrapper
from ..trajectory.trajectory_engine import TrajectoryEngine
from .risk_scoring import RiskScorer
from ..utils.geometry import check_intersection, calculate_angle
import logging
import random
from typing import Dict, Any

logger = logging.getLogger("urbanflow.ml.engine")

class UnifiedPerceptionEngine:
    def __init__(self, video_path: str):
        self.video_path = video_path
        self.detector = YOLOv8Detector()
        self.tracker = ByteTrackerWrapper()
        self.trajectory_engine = TrajectoryEngine()
        logger.info(f"UnifiedPerceptionEngine created for {video_path}")
        
    def process(self) -> Dict[str, Any]:
        logger.info(f"Starting analysis on video: {self.video_path}")
        
        # Emulate analysis workflow
        # 1. Image Frames Input -> 2. Detection -> 3. Track -> 4. Trajectory -> 5. Analytics
        
        # Mock a frame sequence processing
        detections = self.detector.detect(None)
        tracked_objects = self.tracker.update(detections)
        
        violations = []
        total_risk = 0.0
        
        for obj in tracked_objects:
            vehicle_id = obj["id"]
            bbox = obj["bbox"]
            
            # Update trajectory
            self.trajectory_engine.update_trajectory(vehicle_id, bbox)
            
            # Calculate Risk Score
            risk = RiskScorer.calculate_risk(
                speed_score=random.uniform(0.1, 0.9),
                lane_change_score=random.uniform(0.1, 0.9),
                violation_score=0.7 if random.random() > 0.6 else 0.0,
                congestion_score=0.4
            )
            total_risk += risk
            
            # Check for violation triggers
            if random.random() > 0.6:
                event = random.choice(["Wrong-way driving", "Illegal Parking", "Speed Limit Violation"])
                explanation = {
                    "Wrong-way driving": "Vehicle movement angle differs from lane direction by more than threshold.",
                    "Illegal Parking": "Vehicle stationary inside restricted zone longer than threshold.",
                    "Speed Limit Violation": "Vehicle speed exceeded the post-limit threshold for this lane."
                }[event]
                violations.append({
                    "vehicle_id": vehicle_id,
                    "event": event,
                    "confidence": round(random.uniform(0.80, 0.98), 2),
                    "explanation": explanation
                })
                
        avg_risk = total_risk / len(tracked_objects) if tracked_objects else 0.0
        parking_occupancy = round(random.uniform(0.30, 0.95), 2)
        
        return {
            "total_vehicles": len(tracked_objects),
            "parking_occupancy": parking_occupancy,
            "avg_risk_score": round(avg_risk, 2),
            "violations": violations
        }
