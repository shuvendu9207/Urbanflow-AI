import logging

logger = logging.getLogger("urbanflow.ml.tracker")

class ByteTrackerWrapper:
    def __init__(self):
        logger.info("ByteTrackerWrapper initialized")
        
    def update(self, detections):
        # Emulates ByteTrack object tracking, assigning persistent IDs to bounding boxes.
        tracked_objects = []
        for i, det in enumerate(detections):
            vehicle_id = f"V{100 + i}"
            tracked_objects.append({
                "id": vehicle_id,
                "bbox": det["bbox"],
                "class_name": det["class_name"],
                "confidence": det["confidence"]
            })
        return tracked_objects
