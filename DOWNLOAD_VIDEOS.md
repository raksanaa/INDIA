# 🎥 Download Sample Traffic Videos

## Quick Method (No Installation Needed)

### Step 1: Go to Pexels
https://www.pexels.com/search/videos/traffic/

### Step 2: Find Good Videos
Look for:
- "Traffic on highway"
- "Busy intersection"
- "City traffic"
- Videos with multiple vehicles

### Step 3: Download
1. Click on a video
2. Click "Free Download"
3. Choose "Full HD" or "HD"
4. Save as `traffic.mp4`

### Step 4: Move to Project
Move `traffic.mp4` to:
```
c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\
```

### Step 5: Update app.py
Edit line 23 in app.py:
```python
video_source = "traffic.mp4"
```

---

## Recommended Videos from Pexels

### Good Traffic Videos:
1. **Highway Traffic** - Multiple lanes, many cars
   https://www.pexels.com/video/traffic-flow-on-a-highway-2103099/

2. **City Intersection** - Cars, buses, bikes
   https://www.pexels.com/video/traffic-in-the-city-2103100/

3. **Busy Street** - Urban traffic
   https://www.pexels.com/video/cars-on-road-854100/

---

## Alternative: YouTube Videos

### Using Online YouTube Downloader:

1. **Go to:** https://ytmp3.nu/ or https://y2mate.com/

2. **Search YouTube for:**
   - "traffic intersection 4k"
   - "busy traffic junction"
   - "highway traffic"

3. **Good Examples:**
   - https://www.youtube.com/watch?v=MNn9qKG2UFI
   - https://www.youtube.com/watch?v=wqctLW0Hb_0

4. **Download as MP4**

5. **Rename to:** `traffic.mp4`

---

## For Ambulance Demo

### Search for:
- "ambulance in traffic"
- "emergency vehicle siren"
- "ambulance responding"

### Download and save as:
```
traffic_ambulance.mp4
```

### Use in app.py:
```python
video_source = "traffic_ambulance.mp4"
```

---

## Multiple Videos for Demo

### Setup:
```
SmartFlowAI/
├── traffic_normal.mp4      # Regular traffic
├── traffic_heavy.mp4       # Heavy congestion  
├── traffic_ambulance.mp4   # Emergency vehicle
└── app.py
```

### Switch During Demo:
Edit app.py line 23 before each demo:
```python
# For normal traffic demo
video_source = "traffic_normal.mp4"

# For heavy traffic demo
video_source = "traffic_heavy.mp4"

# For ambulance demo
video_source = "traffic_ambulance.mp4"
```

---

## ✅ Verification

After downloading:

1. **Check file exists:**
   ```
   c:\Users\HP\Downloads\INDIA INNOV\INDIA INNOV\SmartFlowAI\traffic.mp4
   ```

2. **Update app.py line 23:**
   ```python
   video_source = "traffic.mp4"
   ```

3. **Test with VLC or Windows Media Player**
   - Video should play
   - Should show vehicles clearly
   - Good lighting and resolution

4. **Run backend:**
   ```bash
   python app.py
   ```

5. **Check terminal:**
   ```
   Video source opened successfully: traffic.mp4
   Frame 30: Detected 8 vehicles - {'car': 5, 'bus': 1, 'truck': 2, 'motorcycle': 0}
   ```

---

## 🎯 Best Video Characteristics

- **Resolution:** 1080p or 720p
- **Duration:** 30+ seconds (will loop automatically)
- **Content:** Multiple vehicle types
- **Angle:** Clear side or front view
- **Lighting:** Daylight, good visibility
- **Quality:** Clear, not blurry

---

## 💡 Pro Tip

Download 2-3 different videos and test which one gives best detection results!

**Your system will work perfectly with good traffic footage! 🚀**
