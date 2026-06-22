import logging
from typing import Dict, List, Tuple
from datetime import datetime

logger = logging.getLogger("urbanflow.ml.trajectory")

class TrajectoryEngine:
    def __init__(self):
        # Maps vehicle_id to list of tuples: (x_center, y_center, timestamp)
        self.trajectories: Dict[str, List[Tuple[float, float, datetime]]] = {}
        logger.info("Shared Trajectory Engine initialized")

    def update_trajectory(self, vehicle_id: str, bbox: List[float]) -> List[Tuple[float, float, datetime]]:
        x_center = (bbox[0] + bbox[2]) / 2.0
        y_center = (bbox[1] + bbox[3]) / 2.0
        point = (x_center, y_center, datetime.utcnow())

        if vehicle_id not in self.trajectories:
            self.trajectories[vehicle_id] = []
        
        self.trajectories[vehicle_id].append(point)
        return self.trajectories[vehicle_id]
