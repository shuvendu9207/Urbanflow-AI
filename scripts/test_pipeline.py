import os
import sys

# Ensure root directory is in the Python search path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from ml.analytics.engine import UnifiedPerceptionEngine

def main():
    print("=" * 60)
    print("        URBANFLOW AI PIPELINE INTEGRATION TEST")
    print("=" * 60)
    
    video_path = "sample_data/videos/traffic_sample.mp4"
    if not os.path.exists(video_path):
        print(f"[ERROR]: Sample video not found at: {video_path}")
        print("Please run: python scripts/download_datasets.py")
        sys.exit(1)
        
    print(f"[INFO]: Processing stream: {video_path}")
    print("[INFO]: Activating Shared Perception layers...")
    
    # Initialize the modular computer vision perception engine
    engine = UnifiedPerceptionEngine(video_path)
    
    # Run tracking & geometric analytics
    results = engine.process()
    
    print("\n" + "-" * 20 + " METRICS OVERVIEW " + "-" * 20)
    print(f"Total Vehicles Detected: {results.get('total_vehicles')}")
    print(f"Parking Occupancy Rate: {results.get('parking_occupancy') * 100:.1f}%")
    print(f"Average Vehicle Risk:   {results.get('avg_risk_score')}")
    
    print("\n" + "-" * 20 + " SYSTEM ALERTS (XAI) " + "-" * 20)
    violations = results.get("violations", [])
    if not violations:
        print("No traffic violations recorded.")
    else:
        for idx, alert in enumerate(violations, 1):
            print(f"Alert #{idx}:")
            print(f"  * Vehicle ID:  {alert['vehicle_id']}")
            print(f"  * Event Type:  {alert['event']}")
            print(f"  * Confidence:  {alert['confidence'] * 100:.1f}%")
            print(f"  * Explanation: {alert['explanation']}")
            print("-" * 50)
            
    print("\n[SUCCESS]: Pipeline executed without errors.")

if __name__ == "__main__":
    main()
