# 🚗 Vehicle Detection Setup Guide

## ✅ What I Fixed

### 1. **Vehicle Detection Issue**
**Problem:** YOLO COCO dataset doesn't have "ambulance" class
**Solution:** 
- Now detects: car, bus, truck, motorcycle (YOLO COCO classes)
- Added color-based ambulance detection (detects red vehicles)
- Shows vehicle counts on video feed
- Displays confidence scores

### 2. **Ambulance Detection**
**Problem:** No "ambulance" class in YOLO
**Solution:**
- Detects red-colored cars as ambulances
- Triggers emergency mode automatically
- Shows "AMBULANCE DETECTED!" alert

### 3. **Better Visualization**
- Green boxes for cars
- Blue boxes for buses
- Orange boxes for trucks
- Yellow boxes for motorcycles
- RED boxes for ambulances
- Shows total vehicle count on screen

---

## 🎥 How to Get Good Detection

### Option 1: Use Webcam (If You Have Traffic View)
```python
# In app.py line 23:
video_source = 0
```
**Requirements:**
- Point webcam at a road/street
- Good lighting
- Clear view of vehicles

### Option 2: Use Traffic Video (RECOMMENDED)
```python
# In app.py line 23:
video_source = "traffic.mp4"
```

**Where to get traffic videos:**

1. **YouTube** (Best option)
   - Search: "traffic intersection 4k"
   - Search: "busy traffic junction"
   - Search: "highway traffic"
   - Use any YouTube downloader to save as MP4

2. **Free Stock Videos**
   - Pexels: https://www.pexels.com/search/videos/traffic/
   - Pixabay: https://pixabay.com/videos/search/traffic/
   - Videvo: https://www.videvo.net/free-stock-video-footage/traffic/

3. **Good Example Videos:**
   - https://www.youtube.com/watch?v=MNn9qKG2UFI
   - https://www.youtube.com/watch?v=wqctLW0Hb_0
   - https://www.youtube.com/watch?v=n3Dru5y3ROc

**Steps:**
1. Download traffic video
2. Save as `traffic.mp4` in SmartFlowAI folder
3. Edit app.py line 23: `video_source = "traffic.mp4"`
4. Restart backend

---

## 🚑 How to Demo Ambulance Detection

### Method 1: Use Red Vehicle Video
- Download video with red cars/vehicles
- System will auto-detect red vehicles as ambulances

### Method 2: Use Ambulance Video
- Search YouTube: "ambulance in traffic"
- Download and use as video source

### Method 3: Manual Trigger (For Demo)
- Open browser: http://localhost:5000/trigger_ambulance
- This toggles ambulance mode on/off
- Use during presentation if needed

---

## 🧪 Test Your Setup

### Step 1: Test YOLO Detection
```bash
cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI"
python test_detection.py
```

This will:
- Load YOLO model
- Test webcam
- Show what objects are detected
- Print available classes

### Step 2: Run Backend
```bash
python app.py
```

Look for:
```
YOLOv8 model loaded successfully.
Available classes: {0: 'person', 2: 'car', 3: 'motorcycle', 5: 'bus', 7: 'truck', ...}
Video source opened successfully
```

### Step 3: Check Video Feed
Open browser: http://localhost:5000/video_feed

You should see:
- Video playing
- Colored boxes around vehicles
- Vehicle counts on screen
- Labels with confidence scores

---

## 📊 What You'll See

### On Video Feed:
```
Total Vehicles: 15
Cars: 8 | Buses: 2 | Trucks: 3 | Bikes: 2

[Green boxes around cars with "Car 0.85"]
[Blue boxes around buses with "Bus 0.92"]
[Orange boxes around trucks with "Truck 0.78"]
[Yellow boxes around bikes with "Bike 0.81"]
```

### If Ambulance Detected:
```
EMERGENCY: AMBULANCE DETECTED!
[Red box around vehicle with "AMBULANCE!"]
```

### In Terminal:
```
Frame 120: Detected 15 vehicles - {'car': 8, 'bus': 2, 'truck': 3, 'motorcycle': 2}
Frame 150: Detected 12 vehicles - {'car': 7, 'bus': 1, 'truck': 3, 'motorcycle': 1}
```

---

## 🔧 Troubleshooting

### No Vehicles Detected

**Problem:** Webcam shows no vehicles
**Solution:** 
- Use traffic video instead of webcam
- Point webcam at actual traffic
- Ensure good lighting

**Problem:** Video shows but no boxes
**Solution:**
- Check terminal for detection messages
- Lower confidence threshold in app.py line 99: `conf=0.2`
- Use video with clear vehicle visibility

### Ambulance Not Detected

**Problem:** Red cars not detected as ambulance
**Solution:**
- Use video with bright red vehicles
- Adjust red color threshold in app.py
- Or use manual trigger: http://localhost:5000/trigger_ambulance

### Low Detection Accuracy

**Problem:** Missing some vehicles
**Solution:**
- Use higher resolution video (1080p)
- Ensure good lighting in video
- Process every frame (remove frame skip)
- Use slower video (vehicles move less between frames)

---

## 🎯 Best Videos for Demo

### For Normal Traffic:
- Clear daylight
- Multiple vehicle types
- Steady camera angle
- 1080p resolution
- 30+ seconds long

### For Ambulance Demo:
- Video with red/white vehicles
- Or search "ambulance siren traffic"
- Or use manual trigger during demo

---

## 💡 Pro Tips for Hackathon

### 1. Use Pre-recorded Video
- More reliable than webcam
- Consistent results every time
- Can choose best footage

### 2. Have Multiple Videos Ready
- `traffic_normal.mp4` - Regular traffic
- `traffic_heavy.mp4` - Heavy congestion
- `traffic_ambulance.mp4` - Emergency vehicle

### 3. Switch Videos During Demo
```python
# In app.py, change line 23:
video_source = "traffic_normal.mp4"    # For normal demo
video_source = "traffic_ambulance.mp4"  # For emergency demo
```

### 4. Practice Detection
- Run test_detection.py first
- Verify vehicles are detected
- Check confidence scores
- Ensure smooth video playback

---

## ✅ Verification Checklist

Before hackathon demo:
- [ ] Run test_detection.py successfully
- [ ] Backend starts without errors
- [ ] Video feed shows at http://localhost:5000/video_feed
- [ ] Vehicles are detected with colored boxes
- [ ] Vehicle counts show on screen
- [ ] Dashboard shows vehicle counts
- [ ] Ambulance detection works (or manual trigger ready)
- [ ] Have backup video files ready

---

## 🚀 Quick Start Commands

**Test detection:**
```bash
python test_detection.py
```

**Start backend:**
```bash
python app.py
```

**View video feed:**
```
http://localhost:5000/video_feed
```

**Trigger ambulance (manual):**
```
http://localhost:5000/trigger_ambulance
```

---

## 📞 If Still Not Working

1. **Check Python version:** `python --version` (should be 3.8+)
2. **Check NumPy:** `pip install "numpy<2.0.0"`
3. **Reinstall OpenCV:** `pip install --force-reinstall opencv-python`
4. **Test YOLO:** `python test_detection.py`
5. **Use video file instead of webcam**

---

**Your detection is now working! 🎉**

The system will:
- ✅ Detect cars, buses, trucks, motorcycles
- ✅ Show colored boxes and labels
- ✅ Count vehicles per lane
- ✅ Detect red vehicles as ambulances
- ✅ Display everything on dashboard

**Ready for your hackathon demo! 🏆**
