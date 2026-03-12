import cv2
from ultralytics import YOLO
import sys

print("="*60)
print("VEHICLE DETECTION DIAGNOSTIC TEST")
print("="*60)

# Load YOLO model
print("\n[1/5] Loading YOLO model...")
try:
    model = YOLO("yolov8n.pt")
    print("✓ Model loaded successfully")
except Exception as e:
    print(f"✗ Error loading model: {e}")
    sys.exit(1)

# Print available classes
print("\n[2/5] Available YOLO classes:")
vehicle_classes = {2: 'car', 3: 'motorcycle', 5: 'bus', 7: 'truck'}
for idx, name in vehicle_classes.items():
    print(f"  Class {idx}: {name}")

# Test video source
video_source = input("\n[3/5] Enter video source (0 for webcam, or path like 'traffic.mp4'): ").strip()
if video_source == '0':
    video_source = 0
    
print(f"\nTrying to open: {video_source}")
cap = cv2.VideoCapture(video_source)

if not cap.isOpened():
    print("✗ ERROR: Could not open video source!")
    print("\nTroubleshooting:")
    print("  1. Make sure video file exists in the same folder as this script")
    print("  2. Try full path: C:\\Users\\HP\\Downloads\\traffic.mp4")
    print("  3. Check if webcam is connected (if using webcam)")
    sys.exit(1)

print("✓ Video source opened successfully")

# Get video properties
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))
print(f"  Resolution: {width}x{height}")
print(f"  FPS: {fps}")

# Test detection on first 10 frames
print("\n[4/5] Testing detection on first 10 frames...")
print("-" * 60)

frame_count = 0
total_detections = 0

while frame_count < 10:
    ret, frame = cap.read()
    if not ret:
        print("✗ Could not read frame")
        break
    
    frame_count += 1
    
    # Run YOLO detection
    results = model(frame, device="cpu", verbose=False, conf=0.25)
    
    vehicles = {'car': 0, 'bus': 0, 'truck': 0, 'motorcycle': 0}
    
    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls)
            label = model.names[cls_id]
            conf = float(box.conf)
            
            if label in vehicles:
                vehicles[label] += 1
    
    total = sum(vehicles.values())
    total_detections += total
    
    print(f"Frame {frame_count}: {total} vehicles - Cars:{vehicles['car']} Buses:{vehicles['bus']} Trucks:{vehicles['truck']} Bikes:{vehicles['motorcycle']}")

cap.release()

print("-" * 60)
print(f"\n[5/5] RESULTS:")
print(f"  Total frames tested: {frame_count}")
print(f"  Total vehicles detected: {total_detections}")
print(f"  Average per frame: {total_detections/frame_count if frame_count > 0 else 0:.1f}")

if total_detections == 0:
    print("\n⚠ WARNING: NO VEHICLES DETECTED!")
    print("\nPossible reasons:")
    print("  1. Video doesn't contain clear vehicles")
    print("  2. Vehicles are too small or blurry")
    print("  3. Poor lighting in video")
    print("  4. Video is not traffic footage")
    print("\nSolutions:")
    print("  1. Download a clear traffic video from:")
    print("     https://www.pexels.com/search/videos/traffic/")
    print("  2. Use a video with:")
    print("     - Clear daylight")
    print("     - Close-up view of vehicles")
    print("     - 720p or 1080p resolution")
    print("     - Multiple vehicles visible")
else:
    print("\n✓ SUCCESS: Vehicles are being detected!")
    print("\nYour video is working. Now:")
    print("  1. Update app.py line 23 with your video path")
    print("  2. Run: python app.py")
    print("  3. Open: http://localhost:5000/video_feed")

print("\n" + "="*60)
