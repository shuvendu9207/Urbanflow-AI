# UrbanFlow AI

UrbanFlow AI is a unified urban mobility intelligence platform that transforms existing CCTV infrastructure into a city-scale system for parking optimization, driver behavior analysis, automated traffic violation detection, and predictive mobility analytics.

## Core Vision
**Detect once. Analyze everywhere.**

## Features
- Smart Parking (Occupancy metrics, live lot spatial maps, illegal parking detection)
- Driver Behavior Analysis (Speed tracking, lane change evaluation, risk scoring)
- Automated Violation Logs (Wrong-way driving detection, speed limit alerts)

## Architecture
- **Frontend**: React, TypeScript, Vite, Tailwind CSS, Recharts
- **Backend**: FastAPI, Python 3.11, SQLAlchemy, Celery
- **CV Engine**: YOLOv8, OpenCV, Shapely
- **Database**: PostgreSQL, Redis
- **Deployment**: Docker, Docker Compose

## Service Containers
All services are fully containerized and managed using Docker Compose.

### Docker Compose Service Terminal
![Docker Compose Terminal](screenshots/docker_compose_up.png)

### Docker Desktop Containers Status
![Docker Desktop Status](screenshots/docker_desktop_containers.png)

## Installation and Execution

1. Ensure the Docker daemon is running on your host system.
2. Build and launch all services in detached mode:
   ```bash
   docker compose up -d --build
   ```
3. Access the dashboard UI at:
   ```
   http://localhost:3000
   ```
4. Access the backend API docs (Swagger UI) at:
   ```
   http://localhost:8001/docs
   ```

## Platform Previews

### 1. Command Center Dashboard
![Command Center](screenshots/dashboard_command_center.png)

### 2. Parking Intelligence Map
![Parking Intelligence](screenshots/dashboard_parking_intel.png)

### 3. Security and Violations Log
![Violations Log](screenshots/dashboard_violations_log.png)

## Pipeline and Integration Testing
To test the core computer vision detection and trajectory scoring modules directly on a sample stream from the CLI:

1. Ensure you have the virtual environment activated and dependencies installed.
2. Execute the integration test script:
   ```bash
   python scripts/test_pipeline.py
   ```

### CLI Integration Test Output
![Integration Test CLI](screenshots/pipeline_test_cli.png)

## Future Scope
- Integration with live city RTSP feeds.
- Distributed edge-node processing using lightweight client daemons.
