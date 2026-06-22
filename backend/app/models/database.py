from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey, JSON
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import datetime
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@db:5432/urbanflow")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Video(Base):
    __tablename__ = "videos"
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    status = Column(String, default="pending")
    upload_time = Column(DateTime, default=datetime.utcnow)
    
    detections = relationship("Detection", back_populates="video")
    violations = relationship("Violation", back_populates="video")

class Vehicle(Base):
    __tablename__ = "vehicles"
    id = Column(String, primary_key=True, index=True)
    type = Column(String)
    first_seen = Column(DateTime, default=datetime.utcnow)
    last_seen = Column(DateTime, default=datetime.utcnow)

    trajectories = relationship("Trajectory", back_populates="vehicle")
    risk_scores = relationship("RiskScore", back_populates="vehicle")

class Detection(Base):
    __tablename__ = "detections"
    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id"))
    vehicle_id = Column(String, ForeignKey("vehicles.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)
    bbox = Column(JSON)
    confidence = Column(Float)
    class_name = Column(String)

    video = relationship("Video", back_populates="detections")

class Trajectory(Base):
    __tablename__ = "trajectories"
    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(String, ForeignKey("vehicles.id"))
    points = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)

    vehicle = relationship("Vehicle", back_populates="trajectories")

class Violation(Base):
    __tablename__ = "violations"
    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id"))
    vehicle_id = Column(String, ForeignKey("vehicles.id"))
    event_type = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
    confidence = Column(Float)
    explanation = Column(String)
    evidence_path = Column(String, nullable=True)

    video = relationship("Video", back_populates="violations")

class ParkingSlot(Base):
    __tablename__ = "parking_slots"
    id = Column(String, primary_key=True, index=True)
    polygon = Column(JSON)
    is_occupied = Column(Integer, default=0)
    last_updated = Column(DateTime, default=datetime.utcnow)

class RiskScore(Base):
    __tablename__ = "risk_scores"
    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(String, ForeignKey("vehicles.id"))
    speed_score = Column(Float)
    lane_change_score = Column(Float)
    violation_score = Column(Float)
    congestion_score = Column(Float)
    overall_score = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

    vehicle = relationship("Vehicle", back_populates="risk_scores")

class AnalyticsSnapshot(Base):
    __tablename__ = "analytics_snapshots"
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    total_vehicles = Column(Integer)
    parking_occupancy = Column(Float)
    avg_risk_score = Column(Float)

Base.metadata.create_all(bind=engine)
