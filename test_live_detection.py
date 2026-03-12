import cv2
from ultralytics import YOLO
import sys

print("LIVE DETECTION TEST - Press 'q' to quit")
print("="*60)

# Load model
model = YOLO("yolov8n.pt")
print("Model loaded")

# Get video source
video_source = input("Enter video path (or 0 for webcam): ").strip()
if video_source == '0':
    video_source = 0

cap = cv2.VideoCapture(video_source)

if not cap.isOpened():
    print("ERROR: Cannot open video!")
    sys.exit(1)

print("Video opened. Showing detection window...")
print("Press 'q' to quit")

frame_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        # Loop video
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue
    
    frame_count += 1
    
    # Run detection
    results = model(frame, device="cpu", verbose=False, conf=0.3)
    
    vehicles = {'car': 0, 'bus': 0, 'truck': 0, 'motorcycle': 0}
    
    for r in results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cls_id = int(box.cls)
            conf = float(box.conf)
            label = model.names[cls_id]
            
            # Draw boxes for vehicles
            if label == 'car':
                vehicles['car'] += 1
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, f"Car {conf:.2f}", (x1, y1-5), 
                          cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            elif label == 'bus':
                vehicles['bus'] += 1
                cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
                cv2.putText(frame, f"Bus {conf:.2f}", (x1, y1-5), 
                          cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
            elif label == 'truck':
                vehicles['truck'] += 1
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 165, 255), 2)
                cv2.putText(frame, f"Truck {conf:.2f}", (x1, y1-5), 
                          cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 165, 255), 2)
            elif label == 'motorcycle':
                vehicles['motorcycle'] += 1
                cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 255, 0), 2)
                cv2.putText(frame, f"Bike {conf:.2f}", (x1, y1-5), 
                          cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)
    
    total = sum(vehicles.values())
    
    # Display stats on frame
    cv2.putText(frame, f"Total: {total}", (10, 30), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(frame, f"Cars:{vehicles['car']} Buses:{vehicles['bus']} Trucks:{vehicles['truck']} Bikes:{vehicles['motorcycle']}", 
               (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    # Show frame
    cv2.imshow('Vehicle Detection Test', frame)
    
    # Print to console
    if frame_count % 30 == 0:  # Every 30 frames
        print(f"Frame {frame_count}: {total} vehicles detected")
    
    # Quit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("\nTest completed!")
