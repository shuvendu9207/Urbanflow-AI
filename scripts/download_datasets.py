import os
import sys
import urllib.request
import argparse

# Define dataset and weights URLs
URLS = {
    "yolov8n.pt": "https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov8n.pt",
    "traffic_sample.mp4": "https://github.com/intel-iot-devkit/sample-videos/raw/master/traffic-vehicle-detection.mp4",
    "pklot": "https://ufpr.dl.ufpr.br/pklot/PKLot.tar.gz",
    "cnrpark": "http://cnrpark.it/dataset/CNR-EXT-150x150.zip"
}

TARGETS = {
    "yolov8n.pt": "sample_data/weights/yolov8n.pt",
    "traffic_sample.mp4": "sample_data/videos/traffic_sample.mp4",
    "pklot": "sample_data/pklot/PKLot.tar.gz",
    "cnrpark": "sample_data/cnrpark/CNR-EXT-150x150.zip"
}

def download_file(url: str, target_path: str):
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    if os.path.exists(target_path):
        print(f"[INFO] File already exists: {target_path} (Skipping)")
        return True
    
    print(f"[INFO] Downloading {url} to {target_path}...")
    try:
        def progress_hook(count, block_size, total_size):
            progress = count * block_size
            if total_size > 0:
                percent = min(100, int(progress * 100 / total_size))
                sys.stdout.write(f"\rProgress: {percent}% ({progress / (1024 * 1024):.2f}MB / {total_size / (1024 * 1024):.2f}MB)")
            else:
                sys.stdout.write(f"\rProgress: {progress / (1024 * 1024):.2f}MB downloaded")
            sys.stdout.flush()

        urllib.request.urlretrieve(url, target_path, progress_hook)
        print(f"\n[SUCCESS] Saved to {target_path}\n")
        return True
    except Exception as e:
        print(f"\n[ERROR] Failed to download {url}: {str(e)}\n")
        return False

def main():
    parser = argparse.ArgumentParser(description="UrbanFlow AI Dataset and Model Weights Downloader")
    parser.add_argument("--all", action="store_true", help="Download all files including large datasets")
    parser.add_argument("--weights", action="store_true", help="Download only YOLOv8 model weights")
    parser.add_argument("--video", action="store_true", help="Download only the sample traffic video")
    parser.add_argument("--pklot", action="store_true", help="Download the complete PKLot dataset archive")
    parser.add_argument("--cnrpark", action="store_true", help="Download the complete CNR-EXT dataset archive")
    
    args = parser.parse_args()
    
    # If no flags are provided, default to downloading core weights and video
    if not (args.all or args.weights or args.video or args.pklot or args.cnrpark):
        print("[INFO] No option specified. Downloading core requirements (YOLOv8 weights & sample video).")
        args.weights = True
        args.video = True

    print("=" * 60)
    print("            URBANFLOW AI DATASET DOWNLOADER")
    print("=" * 60)

    success = True

    if args.all or args.weights:
        success &= download_file(URLS["yolov8n.pt"], TARGETS["yolov8n.pt"])
    
    if args.all or args.video:
        success &= download_file(URLS["traffic_sample.mp4"], TARGETS["traffic_sample.mp4"])
        
    if args.all or args.pklot:
        print("[WARNING] The PKLot dataset is approximately 5.0 GB. This may take a long time to download.")
        success &= download_file(URLS["pklot"], TARGETS["pklot"])
        
    if args.all or args.cnrpark:
        print("[WARNING] The CNRPark dataset is approximately 2.5 GB. This may take a long time to download.")
        success &= download_file(URLS["cnrpark"], TARGETS["cnrpark"])

    if success:
        print("[SUCCESS] All requested downloads finished successfully.")
    else:
        print("[WARNING] Some downloads failed or were interrupted.")

if __name__ == "__main__":
    main()
