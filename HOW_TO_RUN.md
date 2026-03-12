# 🚀 HOW TO RUN - SmartFlow AI

## ⚡ SUPER SIMPLE - 3 Steps

### Step 1: Fix Frontend (One Time Only)
```
1. Go to folder: smartflow-dashboard
2. Double-click: ULTIMATE_FIX.bat
3. Wait for it to complete
```

### Step 2: Start Backend
```
1. Open Command Prompt (cmd)
2. Type:
   cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI"
   python app.py
3. Keep this window open
```

### Step 3: Start Frontend
```
1. Open ANOTHER Command Prompt (cmd)
2. Type:
   cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\smartflow-dashboard"
   npm run dev
3. Keep this window open
```

### Step 4: Open Browser
```
Go to: http://localhost:5173
```

---

## 📺 DETAILED STEP-BY-STEP

### FIRST TIME SETUP (Do Once)

#### 1. Fix Frontend esbuild Error
- Navigate to: `c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\smartflow-dashboard`
- Double-click: **ULTIMATE_FIX.bat**
- Wait until you see "Fix Complete!"
- Press any key to close

#### 2. Fix Backend NumPy Error (If Needed)
- Open Command Prompt
- Type:
```bash
cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI"
pip uninstall -y numpy
pip install "numpy<2.0.0"
```

---

### EVERY TIME YOU WANT TO RUN

#### Method 1: Manual (Recommended for First Time)

**Terminal 1 - Backend:**
```bash
cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI"
python app.py
```

You should see:
```
==================================================
SmartFlow AI - Traffic Management System
==================================================
Video Source: 0
Backend Server: http://localhost:5000
==================================================
 * Running on http://127.0.0.1:5000
```

**Terminal 2 - Frontend:**
```bash
cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\smartflow-dashboard"
npm run dev
```

You should see:
```
VITE v5.4.10  ready in 500 ms

➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
```

**Browser:**
- Open: http://localhost:5173
- You should see the SmartFlow AI dashboard!

---

#### Method 2: Automatic (After First Time Works)

Double-click: **START_DEMO.bat** (in SmartFlowAI folder)

This opens both backend and frontend automatically.

---

## ✅ VERIFICATION

### Backend is Working When You See:
```
✓ YOLOv8 model loaded successfully
✓ Video source opened successfully
✓ Running on http://127.0.0.1:5000
```

### Frontend is Working When You See:
```
✓ VITE ready
✓ Local: http://localhost:5173/
✓ No esbuild errors
```

### Dashboard is Working When You See:
- Live video feed
- Vehicle detection boxes
- Lane statistics
- Green/Red signal indicators

---

## 🎥 IMPORTANT: Getting Vehicle Detection to Work

Your webcam might not show traffic. Here's what to do:

### Option 1: Download Traffic Video (RECOMMENDED)

1. **Go to Pexels:**
   https://www.pexels.com/search/videos/traffic/

2. **Download a traffic video:**
   - Click any traffic video
   - Click "Free Download"
   - Choose "HD" or "Full HD"
   - Save as `traffic.mp4`

3. **Move to project folder:**
   ```
   c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\traffic.mp4
   ```

4. **Edit app.py (line 23):**
   Change from:
   ```python
   video_source = 0
   ```
   To:
   ```python
   video_source = "traffic.mp4"
   ```

5. **Restart backend** (Ctrl+C then `python app.py` again)

### Option 2: Use Webcam
- Point your webcam at a road/street with traffic
- Ensure good lighting
- Backend will detect vehicles automatically

---

## 🚑 AMBULANCE DETECTION

### Automatic Detection:
- System detects red-colored vehicles as ambulances
- Use video with red cars/ambulances

### Manual Trigger (For Demo):
- Open browser: http://localhost:5000/trigger_ambulance
- This toggles ambulance mode on/off
- Use during presentation

---

## 🔧 TROUBLESHOOTING

### Problem: Frontend shows esbuild error

**Solution:**
```bash
cd smartflow-dashboard
ULTIMATE_FIX.bat
```

### Problem: Backend shows NumPy error

**Solution:**
```bash
pip uninstall -y numpy
pip install "numpy<2.0.0"
```

### Problem: No vehicles detected

**Solution:**
- Download traffic video from Pexels
- Save as traffic.mp4
- Edit app.py line 23: `video_source = "traffic.mp4"`
- Restart backend

### Problem: Video feed not showing

**Solution:**
- Check backend is running on port 5000
- Check terminal for errors
- Try using video file instead of webcam

### Problem: Port already in use

**Solution:**
```bash
# Kill existing processes
taskkill /F /IM python.exe
taskkill /F /IM node.exe
# Then restart
```

---

## 📋 QUICK COMMANDS REFERENCE

### Start Backend:
```bash
cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI"
python app.py
```

### Start Frontend:
```bash
cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\smartflow-dashboard"
npm run dev
```

### Test Detection:
```bash
cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI"
python test_detection.py
```

### Fix Frontend:
```bash
cd smartflow-dashboard
ULTIMATE_FIX.bat
```

### Fix Backend:
```bash
pip install "numpy<2.0.0" opencv-python
```

---

## 🎯 FOR HACKATHON DEMO

### Before Judges Arrive:

1. **Download traffic video** (see DOWNLOAD_VIDEOS.md)
2. **Test everything:**
   ```bash
   python test_detection.py
   python app.py
   npm run dev
   ```
3. **Verify in browser:** http://localhost:5173
4. **Check vehicle detection is working**
5. **Have backup video ready**

### During Demo:

1. **Show live video feed** - "This is YOLO detecting vehicles in real-time"
2. **Point to vehicle counts** - "See the system counting cars, buses, trucks"
3. **Show signal timing** - "Green light duration adjusts based on density"
4. **Trigger ambulance** - "Watch emergency vehicle priority"

---

## 📞 STILL NOT WORKING?

### Run Complete Fix:
```bash
# Fix backend
cd "c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI"
pip uninstall -y numpy opencv-python
pip install "numpy<2.0.0" opencv-python

# Fix frontend
cd smartflow-dashboard
rmdir /s /q node_modules
del package-lock.json
npm install

# Test
python test_detection.py
python app.py
npm run dev
```

---

## ✅ SUCCESS CHECKLIST

- [ ] Backend starts without errors
- [ ] Frontend starts without esbuild error
- [ ] Dashboard loads at http://localhost:5173
- [ ] Video feed shows
- [ ] Vehicles are detected with colored boxes
- [ ] Vehicle counts update in real-time
- [ ] Signal timing changes based on density
- [ ] Ambulance detection works (or manual trigger ready)

---

## 🎉 YOU'RE READY!

Once you see:
- ✅ Backend running on port 5000
- ✅ Frontend running on port 5173
- ✅ Dashboard showing in browser
- ✅ Vehicles being detected

**Your SmartFlow AI system is working perfectly! 🚀**

---

## 📚 MORE HELP

- **Detection not working?** → Read DETECTION_GUIDE.md
- **Need traffic videos?** → Read DOWNLOAD_VIDEOS.md
- **Preparing presentation?** → Read PRESENTATION_GUIDE.md
- **Complete overview?** → Read COMPLETE_GUIDE.md

**Good luck with your hackathon! 🏆**
