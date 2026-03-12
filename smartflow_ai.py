import cv2
import numpy as np
from ultralytics import YOLO

def activate_green_corridor():
    print("\n[ALERT] 🚑 Ambulance Detected!")
    print("[ACTION] Priority Mode Activated")
    print("[ACTION] Current lane   -> Green")
    print("[ACTION] Next Intersect -> Green")
    print("[ACTION] Other lanes    -> Red")
    print("[INFO] Green Corridor established. Priority passage secured.\n")

def main():
    print("Initializing SmartFlow AI...")
    model = YOLO("yolov8n.pt") # You only look once model
    
    # We will use a mock video or default camera. For now, we will open a video file.
    # Replace 'traffic.mp4' with an actual path if available, or use 0 for webcam.
    video_source = "traffic.mp4" 
    
    cap = cv2.VideoCapture(video_source)
    if not cap.isOpened():
        print(f"Error: Could not open video source '{video_source}'.")
        print("Please ensure you have a 'traffic.mp4' file in this directory.")
        return

    print("Starting Video Feed Analysis...")
    
    # Simple counting simulation for lanes based on overall detections
    # In a real scenario, we would map coordinate boxes to specific lane regions.
    frame_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("End of video stream or error reading frame.")
            break

        frame_count += 1
        
        # Analyze every 5th frame to simulate a reasonable fps
        if frame_count % 5 != 0:
            continue

        # Run inference
        results = model(frame)
        
        vehicle_counts = {'car': 0, 'bus': 0, 'truck': 0, 'motorcycle': 0}
        ambulance_detected = False

        for r in results:
            for box in r.boxes:
                # Get coordinates and class
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cls_id = int(box.cls)
                label = model.names[cls_id]

                # Draw bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, label, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
                
                # Count and check for ambulances
                if label in vehicle_counts:
                    vehicle_counts[label] += 1
                elif label == 'ambulance': # Assuming model can detect ambulance
                    ambulance_detected = True
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3) # Red box for ambulance

        # Output current traffic density (Simulated Lane data based on detections)
        total_vehicles = sum(vehicle_counts.values())
        print(f"\n--- Frame {frame_count} ---")
        print(f"Detected: {total_vehicles} vehicles ({vehicle_counts})")
        
        # Simulate green time
        if total_vehicles > 20:
            green_time = 40
        elif total_vehicles > 10:
            green_time = 25
        else:
            green_time = 10
        print(f"Calculated Optimal Green Time: {green_time} sec")
        
        if ambulance_detected:
            activate_green_corridor()

        cv2.imshow("SmartFlow AI - Traffic Detection", frame)

        # Press ESC to exit
        if cv2.waitKey(1) == 27:
            print("Exiting...")
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
