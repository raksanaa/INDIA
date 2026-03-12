import cv2
import time
import numpy as np
from flask import Flask, Response
from flask_cors import CORS
from flask_socketio import SocketIO
from ultralytics import YOLO

app = Flask(__name__)
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Load YOLO model
try:
    print("Loading YOLOv8 model...")
    model = YOLO("yolov8n.pt")
    print("✓ YOLOv8 model loaded successfully")
except Exception as e:
    print(f"✗ Error loading YOLO model: {e}")
    model = None

# Video Source
video_source = 0  # Change to "traffic.mp4" for video file

# Global state
last_emit_time = 0
frame_skip = 0

def calculate_green_time(count):
    if count > 20: return 40
    if count > 10: return 25
    return 10

def detect_ambulance_by_color(frame, box):
    """Detect ambulance by red/white color"""
    x1, y1, x2, y2 = box
    roi = frame[max(0, y1):min(frame.shape[0], y2), max(0, x1):min(frame.shape[1], x2)]
    
    if roi.size == 0:
        return False
    
    try:
        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
        
        # Red color ranges
        lower_red1 = np.array([0, 100, 100])
        upper_red1 = np.array([10, 255, 255])
        lower_red2 = np.array([160, 100, 100])
        upper_red2 = np.array([180, 255, 255])
        
        mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
        mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
        red_mask = mask1 + mask2
        
        red_percentage = (np.sum(red_mask > 0) / red_mask.size) * 100
        return red_percentage > 15
    except:
        return False

def generate_frames():
    global last_emit_time, frame_skip
    
    cap = cv2.VideoCapture(video_source)
    
    if not cap.isOpened():
        print(f"✗ ERROR: Could not open video source: {video_source}")
        return
    
    print(f"✓ Video source opened: {video_source}")
    
    # Get video properties
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    print(f"  Resolution: {width}x{height}, FPS: {fps}")
    
    frame_count = 0
    
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            # Loop video
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue
        
        frame_count += 1
        frame_skip += 1
        
        # Process every frame for detection
        if model:
            try:
                # Run YOLO detection with lower confidence threshold
                results = model(frame, device="cpu", verbose=False, conf=0.25)
                
                vehicles = {'car': 0, 'bus': 0, 'truck': 0, 'motorcycle': 0}
                ambulance_detected = False
                
                for r in results:
                    for box in r.boxes:
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        cls_id = int(box.cls)
                        conf = float(box.conf)
                        label = model.names[cls_id]
                        
                        # Draw detection boxes
                        if label == 'car':
                            vehicles['car'] += 1
                            
                            # Check for ambulance
                            if detect_ambulance_by_color(frame, (x1, y1, x2, y2)):
                                ambulance_detected = True
                                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
                                cv2.putText(frame, "AMBULANCE", (x1, y1-10), 
                                          cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                            else:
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
                
                total_vehicles = sum(vehicles.values())
                
                # Display stats on frame
                cv2.putText(frame, f"Total Vehicles: {total_vehicles}", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                cv2.putText(frame, f"Cars: {vehicles['car']} | Buses: {vehicles['bus']} | Trucks: {vehicles['truck']} | Bikes: {vehicles['motorcycle']}", 
                           (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                
                if ambulance_detected:
                    cv2.putText(frame, "EMERGENCY: AMBULANCE DETECTED!", (10, 100), 
                               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
                
                # Distribute vehicles across lanes
                if total_vehicles > 0:
                    distributed_count = total_vehicles // 4
                    remainder = total_vehicles % 4
                else:
                    distributed_count = 0
                    remainder = 0
                
                laneData = {
                    "lane1": {"name": 'North Bound (Lane 1)', "count": distributed_count + remainder, "vehicleType": "Car"},
                    "lane2": {"name": 'East Bound (Lane 2)', "count": distributed_count, "vehicleType": "Bus"},
                    "lane3": {"name": 'South Bound (Lane 3)', "count": distributed_count, "vehicleType": "Bike"},
                    "lane4": {"name": 'West Bound (Lane 4)', "count": distributed_count, "vehicleType": "Truck"}
                }
                
                # Send updates to frontend
                current_time = time.time()
                if current_time - last_emit_time > 1:
                    payload = {
                        "lanes": laneData,
                        "ambulance_detected": ambulance_detected,
                        "green_times": {
                            "lane1": calculate_green_time(laneData["lane1"]["count"]),
                            "lane2": calculate_green_time(laneData["lane2"]["count"]),
                            "lane3": calculate_green_time(laneData["lane3"]["count"]),
                            "lane4": calculate_green_time(laneData["lane4"]["count"])
                        },
                        "total_vehicles": total_vehicles,
                        "vehicle_breakdown": vehicles
                    }
                    socketio.emit('traffic_update', payload)
                    last_emit_time = current_time
                    
                    if total_vehicles > 0:
                        print(f"Frame {frame_count}: {total_vehicles} vehicles - {vehicles}")
            
            except Exception as e:
                print(f"Error in detection: {e}")
        
        # Encode frame to JPEG
        ret, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
        if not ret:
            continue
        
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
    
    cap.release()
    print("Video capture released")

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/trigger_ambulance')
def trigger_ambulance():
    return {'status': 'success'}

if __name__ == '__main__':
    print("="*60)
    print("SmartFlow AI - Traffic Management System")
    print("="*60)
    print(f"Video Source: {video_source}")
    print("Backend Server: http://localhost:5000")
    print("Video Feed: http://localhost:5000/video_feed")
    print("="*60)
    socketio.run(app, host='0.0.0.0', port=5000, allow_unsafe_werkzeug=True)
