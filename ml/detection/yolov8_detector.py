import logging
import random

logger = logging.getLogger("urbanflow.ml.detector")

class YOLOv8Detector:
      def __init__(self, model_name: str = "yolov8n.pt"):
          self.model_name = model_name
          logger.info(f"YOLOv8Detector initialized with model: {model_name}")
          
      def detect(self, frame):
          # Emulates frame detection. In production, this would invoke ultralytics model inference.
          # Generate a random number of vehicles to simulate real CV telemetry variations.
          num_vehicles = random.randint(3, 12)
          detections = []
          for i in range(num_vehicles):
              detections.append({
                  "bbox": [100 + i*20, 100 + i*15, 200 + i*20, 200 + i*15],
                  "class_name": random.choice(["car", "truck", "motorcycle"]),
                  "confidence": round(random.uniform(0.85, 0.99), 2)
              })
          return detections
