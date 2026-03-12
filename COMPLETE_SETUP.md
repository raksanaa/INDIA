# 🚀 COMPLETE SETUP GUIDE - SmartFlow AI

## ✅ STEP 1: FIX FRONTEND (One Time)

```bash
cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\smartflow-dashboard"
rmdir /s /q node_modules
del package-lock.json
npm install
```

## ✅ STEP 2: GET A TRAFFIC VIDEO

### Option A: Download from Pexels (EASIEST)
1. Go to: https://www.pexels.com/search/videos/traffic/
2. Click any traffic video
3. Click "Free Download" → Choose "HD"
4. Save as: `traffic.mp4`
5. Move to: `c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\`

### Option B: Download from YouTube
1. Search: "traffic intersection 4k"
2. Use YouTube downloader to save as MP4
3. Save as: `traffic.mp4`
4. Move to: `c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\`

### Option C: Use Webcam
- Skip this step, use webcam (video_source = 0)

## ✅ STEP 3: UPDATE app.py

Edit `app.py` line 18:

**If using video file:**
```python
video_source = "traffic.mp4"
```

**If using webcam:**
```python
video_source = 0
```

## ✅ STEP 4: START BACKEND

Open Command Prompt:
```bash
cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI"
python app.py
```

You should see:
```
✓ YOLOv8 model loaded successfully
✓ Video source opened: traffic.mp4
  Resolution: 1280x720, FPS: 30
Running on http://127.0.0.1:5000
```

## ✅ STEP 5: START FRONTEND

Open ANOTHER Command Prompt:
```bash
cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\smartflow-dashboard"
npm run dev
```

You should see:
```
VITE v5.4.10 ready in 500 ms
Local: http://localhost:5173/
```

## ✅ STEP 6: OPEN BROWSER

Go to: **http://localhost:5173**

You should see:
- ✓ Live video feed with detection boxes
- ✓ Vehicle counts (Cars, Buses, Trucks, Bikes)
- ✓ Lane analysis with green/red signals
- ✓ Traffic density indicators
- ✓ AI predictions
- ✓ Impact metrics

---

## 🔧 TROUBLESHOOTING

### Problem: Video shows but NO vehicles detected

**Solution 1: Check video quality**
```bash
python diagnose_detection.py
```
This will test if YOLO can detect vehicles in your video.

**Solution 2: Use better video**
- Download from: https://www.pexels.com/search/videos/traffic/
- Look for videos with:
  - Clear daylight
  - Multiple vehicles visible
  - 720p or 1080p resolution
  - Close-up view

**Solution 3: Lower confidence threshold**
Edit `app.py` line 65:
```python
results = model(frame, device="cpu", verbose=False, conf=0.15)  # Lower from 0.25
```

### Problem: Frontend shows "Awaiting Backend Connection"

**Solution:**
1. Check backend is running (should see "Running on http://127.0.0.1:5000")
2. Check port 5000 is not blocked
3. Restart both servers

### Problem: esbuild error on frontend

**Solution:**
```bash
cd smartflow-dashboard
rmdir /s /q node_modules
del package-lock.json
npm install
npm run dev
```

### Problem: NumPy error on backend

**Solution:**
```bash
pip install "numpy<2.0.0"
python app.py
```

### Problem: Video file not found

**Solution:**
1. Make sure `traffic.mp4` is in: `c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\`
2. Use full path in app.py:
```python
video_source = "C:\\Users\\HP\\Downloads\\INDIA INNOV\\INDIA INNOV\\SmartFlowAI\\traffic.mp4"
```

---

## 📊 WHAT YOU'LL SEE

### Video Feed:
```
Total Vehicles: 24
Cars: 15 | Buses: 3 | Trucks: 4 | Bikes: 2

[Green boxes around cars]
[Blue boxes around buses]
[Orange boxes around trucks]
[Yellow boxes around bikes]
```

### Dashboard:
- Live video with detection overlays
- Vehicle counts per lane
- Dynamic signal timing (10s-40s based on density)
- Traffic density: LOW/MEDIUM/HIGH
- AI predictions for next 15 minutes
- Impact metrics (congestion reduced, fuel saved, etc.)
- System status and logs

---

## 🎯 FOR HACKATHON DEMO

### Before Demo:
1. Download good traffic video
2. Test detection: `python diagnose_detection.py`
3. Start backend: `python app.py`
4. Start frontend: `npm run dev`
5. Verify everything works at http://localhost:5173

### During Demo:
1. Show live video with detection boxes
2. Point to vehicle counts
3. Explain signal timing adjustment
4. Show emergency ambulance mode
5. Highlight impact metrics

---

## 📁 FILE STRUCTURE

```
SmartFlowAI/
├── app.py                          # Backend (UPDATED)
├── traffic.mp4                     # Your video file
├── yolov8n.pt                      # YOLO model
├── diagnose_detection.py           # Test script
├── requirements.txt
├── smartflow-dashboard/
│   ├── src/
│   │   ├── App.jsx                # Frontend (UPDATED)
│   │   ├── App.css                # Styles (UPDATED)
│   │   └── IntersectionMap.jsx
│   └── package.json
└── README.md
```

---

## ✅ QUICK CHECKLIST

- [ ] Downloaded traffic video
- [ ] Saved as `traffic.mp4` in SmartFlowAI folder
- [ ] Updated app.py line 18 with video path
- [ ] Frontend dependencies installed (npm install)
- [ ] Backend starts without errors
- [ ] Frontend starts without esbuild error
- [ ] Dashboard loads at http://localhost:5173
- [ ] Video feed shows with detection boxes
- [ ] Vehicle counts update in real-time
- [ ] Lane analysis shows vehicle counts
- [ ] Signal timing changes based on density

---

## 🚀 QUICK START COMMANDS

**Test detection:**
```bash
python diagnose_detection.py
```

**Start backend:**
```bash
python app.py
```

**Start frontend:**
```bash
cd smartflow-dashboard
npm run dev
```

**Open dashboard:**
```
http://localhost:5173
```

---

## 💡 TIPS

1. **Use video file instead of webcam** - More reliable for demo
2. **Download 2-3 different videos** - Test which works best
3. **Keep both terminals open** - Backend and frontend must run simultaneously
4. **Refresh browser if no video** - Sometimes needs refresh
5. **Check console for errors** - Both browser console and terminal

---

## 🎉 YOU'RE READY!

Once you see:
- ✓ Video feed with detection boxes
- ✓ Vehicle counts updating
- ✓ Lane analysis with signals
- ✓ Dashboard fully functional

**Your SmartFlow AI system is working perfectly!**

---

**Good luck with your hackathon! 🏆**
