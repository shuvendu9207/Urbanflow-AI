from fastapi import APIRouter, UploadFile, File, Depends, WebSocket, WebSocketDisconnect, HTTPException, status
from sqlalchemy.orm import Session
from ..models import database as db_models
from ..schemas import schemas
from ..workers.tasks import process_video_task
import shutil
import os
import logging
from typing import List, Dict, Any
from datetime import datetime

# Configure structured logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("urbanflow.api")

api_router = APIRouter()

# Dependency for database session
def get_db():
    db = db_models.SessionLocal()
    try:
        yield db
    except Exception as e:
        logger.error(f"Database session error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database transaction error"
        )
    finally:
        db.close()

# WebSocket connection manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"New client connected. Active connections: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
        logger.info(f"Client disconnected. Active connections: {len(self.active_connections)}")

    async def broadcast(self, message: Dict[str, Any]):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error(f"Error broadcasting message to client: {str(e)}")

manager = ConnectionManager()

@api_router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # Maintain connection, handle incoming control messages if any
            data = await websocket.receive_text()
            await websocket.send_json({"status": "acknowledged", "received": data})
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@api_router.post("/upload", status_code=status.HTTP_202_ACCEPTED)
async def upload_video(file: UploadFile = File(...), db: Session = Depends(get_db)):
    logger.info(f"Uploading file: {file.filename}")
    os.makedirs("sample_data/uploads", exist_ok=True)
    file_path = f"sample_data/uploads/{file.filename}"
    
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        logger.error(f"Failed to save uploaded file {file.filename}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to save video upload"
        )
    
    video = db_models.Video(filename=file.filename, status="processing")
    db.add(video)
    db.commit()
    db.refresh(video)
    
    # Trigger async processing background task via Celery
    process_video_task.delay(video.id, file_path)
    
    # Broadcast status change to connected WebSocket clients
    await manager.broadcast({"event": "job_started", "job_id": video.id, "filename": file.filename})
    
    return {"job_id": video.id, "status": "processing"}

@api_router.get("/jobs/{job_id}", response_model=schemas.VideoResponse)
def get_job_status(job_id: int, db: Session = Depends(get_db)):
    video = db.query(db_models.Video).filter(db_models.Video.id == job_id).first()
    if not video:
        logger.warning(f"Job not found: {job_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Job ID {job_id} not found"
        )
    return video

@api_router.get("/analytics", response_model=schemas.AnalyticsSnapshotResponse)
def get_analytics(db: Session = Depends(get_db)):
    snapshot = db.query(db_models.AnalyticsSnapshot).order_by(db_models.AnalyticsSnapshot.timestamp.desc()).first()
    if not snapshot:
        logger.warning("No analytics snapshot found in database")
        # Return fallback mock snapshot to prevent UI failures in dev mode
        return schemas.AnalyticsSnapshotResponse(
            id=0,
            timestamp=datetime.utcnow(),
            total_vehicles=0,
            parking_occupancy=0.0,
            avg_risk_score=0.0
        )
    return snapshot

@api_router.get("/violations", response_model=List[schemas.ViolationResponse])
def get_violations(db: Session = Depends(get_db)):
    violations = db.query(db_models.Violation).order_by(db_models.Violation.timestamp.desc()).limit(50).all()
    return violations

@api_router.get("/vehicles/{vehicle_id}", response_model=schemas.VehicleResponse)
def get_vehicle_details(vehicle_id: str, db: Session = Depends(get_db)):
    vehicle = db.query(db_models.Vehicle).filter(db_models.Vehicle.id == vehicle_id).first()
    if not vehicle:
        logger.warning(f"Vehicle {vehicle_id} not found")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Vehicle ID {vehicle_id} not found"
        )
    return vehicle

@api_router.get("/reports/{report_id}", response_model=schemas.ReportResponse)
def get_report(report_id: int, db: Session = Depends(get_db)):
    # Simulates report compilation
    total_violations = db.query(db_models.Violation).count()
    latest_snapshot = db.query(db_models.AnalyticsSnapshot).order_by(db_models.AnalyticsSnapshot.timestamp.desc()).first()
    
    summary = {
        "efficiency": "Optimal" if (latest_snapshot.parking_occupancy if latest_snapshot else 0.0) < 0.9 else "Congested",
        "primary_violations": ["Wrong-way driving", "Illegal Parking"]
    }
    
    return schemas.ReportResponse(
        report_id=report_id,
        generated_at=datetime.utcnow(),
        summary=summary,
        violations_count=total_violations,
        parking_efficiency=1.0 - (latest_snapshot.parking_occupancy if latest_snapshot else 0.0)
    )
