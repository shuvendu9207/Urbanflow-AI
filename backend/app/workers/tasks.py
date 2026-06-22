from celery import Celery
import os
import sys
from ..models.database import SessionLocal, Video, Violation, AnalyticsSnapshot, Vehicle
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))
from ml.analytics.engine import UnifiedPerceptionEngine

REDIS_URL = os.getenv("CELERY_BROKER_URL", "redis://redis:6379/0")
celery_app = Celery("urbanflow_tasks", broker=REDIS_URL, backend=REDIS_URL)

@celery_app.task
def process_video_task(video_id: int, file_path: str):
    db = SessionLocal()
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video: return
    
    try:
        engine = UnifiedPerceptionEngine(file_path)
        results = engine.process()
        
        for v in results.get("violations", []):
            vehicle_id = str(v["vehicle_id"])
            # Ensure the vehicle exists in database to satisfy foreign key constraint
            vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
            if not vehicle:
                vehicle = Vehicle(id=vehicle_id, type="car")
                db.add(vehicle)
                db.flush()  # Commit vehicle record to active transaction session
            
            violation = Violation(
                video_id=video_id,
                vehicle_id=vehicle_id,
                event_type=v["event"],
                confidence=v["confidence"],
                explanation=v["explanation"]
            )
            db.add(violation)
            
        snapshot = AnalyticsSnapshot(
            total_vehicles=results.get("total_vehicles", 0),
            parking_occupancy=results.get("parking_occupancy", 0.0),
            avg_risk_score=results.get("avg_risk_score", 0.0)
        )
        db.add(snapshot)
        
        video.status = "completed"
        db.commit()
    except Exception as e:
        db.rollback()
        # Recover session to update video status to failed
        try:
            video = db.query(Video).filter(Video.id == video_id).first()
            if video:
                video.status = "failed"
                db.commit()
        except Exception:
            pass
        raise e
    finally:
        db.close()
