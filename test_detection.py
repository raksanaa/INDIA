import cv2
from ultralytics import YOLO

print("Testing YOLO Vehicle Detection...")
print("="*50)

# Load model
model = YOLO("yolov8n.pt")
print(f"Model loaded successfully!")
print(f"\nAvailable classes in YOLO COCO:")
for idx, name in model.names.items():
    print(f"  {idx}: {name}")

print("\n" + "="*50)
print("Vehicle classes we're tracking:")
print("  - car (class 2)")
print("  - motorcycle (class 3)")
print("  - bus (class 5)")
print("  - truck (class 7)")
print("="*50)

# Test with webcam
print("\nTesting webcam...")
cap = cv2.VideoCapture(0)

if cap.isOpened():
    print("✓ Webcam opened successfully")
    ret, frame = cap.read()
    if ret:
        print("✓ Frame captured successfully")
        print(f"  Frame size: {frame.shape}")
        
        # Run detection
        results = model(frame, verbose=False)
        print(f"✓ YOLO detection completed")
        
        for r in results:
            print(f"  Detected {len(r.boxes)} objects")
            for box in r.boxes:
                cls_id = int(box.cls)
                label = model.names[cls_id]
                conf = float(box.conf)
                print(f"    - {label} (confidence: {conf:.2f})")
    cap.release()
else:
    print("✗ Could not open webcam")
    print("  Try using a traffic video file instead")

print("\n" + "="*50)
print("Test complete!")
print("\nTo use a video file instead of webcam:")
print("  1. Download a traffic video")
print("  2. Save it as 'traffic.mp4' in SmartFlowAI folder")
print("  3. Edit app.py line 23: video_source = 'traffic.mp4'")
print("="*50)
