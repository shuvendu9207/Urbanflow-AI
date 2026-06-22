from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional, Dict, Any

class VideoBase(BaseModel):
    filename: str

class VideoResponse(VideoBase):
    id: int
    status: str
    upload_time: datetime

    class Config:
        from_attributes = True

class VehicleResponse(BaseModel):
    id: str
    type: str
    first_seen: datetime
    last_seen: datetime

    class Config:
        from_attributes = True

class ViolationResponse(BaseModel):
    id: int
    video_id: int
    vehicle_id: str
    event_type: str
    timestamp: datetime
    confidence: float
    explanation: str
    evidence_path: Optional[str] = None

    class Config:
        from_attributes = True

class AnalyticsSnapshotResponse(BaseModel):
    id: int
    timestamp: datetime
    total_vehicles: int
    parking_occupancy: float
    avg_risk_score: float

    class Config:
        from_attributes = True

class ReportResponse(BaseModel):
    report_id: int
    generated_at: datetime
    summary: Dict[str, Any]
    violations_count: int
    parking_efficiency: float
