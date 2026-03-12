# 🎥 Sample Traffic Videos for Demo

## Why Use Sample Videos?

If your webcam doesn't show good results or you want consistent demo behavior, use pre-recorded traffic videos.

---

## 📥 Download Sample Traffic Videos

### Option 1: YouTube Traffic Videos
Search YouTube for: "traffic intersection 4k" or "busy traffic junction"

Good examples:
- https://www.youtube.com/watch?v=MNn9qKG2UFI (Busy intersection)
- https://www.youtube.com/watch?v=wqctLW0Hb_0 (Traffic jam)
- https://www.youtube.com/watch?v=n3Dru5y3ROc (Highway traffic)

Use a YouTube downloader to save as MP4.

### Option 2: Free Stock Videos
- **Pexels:** https://www.pexels.com/search/videos/traffic/
- **Pixabay:** https://pixabay.com/videos/search/traffic/
- **Videvo:** https://www.videvo.net/free-stock-video-footage/traffic/

Download 1080p MP4 format.

---

## 🔧 How to Use Video File Instead of Webcam

1. Download a traffic video (save as `traffic.mp4`)
2. Put it in the SmartFlowAI folder
3. Edit `app.py` line 23:

**Change from:**
```python
video_source = 0  # Webcam
```

**Change to:**
```python
video_source = "traffic.mp4"  # Video file
```

4. Restart the backend server

---

## 🎯 Best Videos for Demo

Look for videos with:
- ✅ Clear view of intersection
- ✅ Multiple vehicle types (cars, buses, bikes)
- ✅ Good lighting
- ✅ 1080p or higher resolution
- ✅ At least 30 seconds long

---

## 🚑 For Emergency Vehicle Demo

Search for: "ambulance in traffic" or "emergency vehicle siren"

YOLO can detect ambulances if they're clearly visible in the frame.

---

## 💡 Pro Tip

Have 2-3 different videos ready:
1. **Normal traffic** - For showing density detection
2. **Heavy traffic** - For showing high green time allocation
3. **Emergency vehicle** - For showing ambulance priority

Switch between them during demo by changing `video_source` in app.py.

---

## 🔄 Loop Video Automatically

The code already loops videos automatically (see app.py line 48):
```python
cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # Restart video
```

So your demo can run continuously!

---

## 📁 Recommended Folder Structure

```
SmartFlowAI/
├── app.py
├── traffic_normal.mp4      # Normal traffic
├── traffic_heavy.mp4       # Heavy congestion
├── traffic_ambulance.mp4   # Emergency vehicle
└── yolov8n.pt
```

Then switch in code:
```python
video_source = "traffic_normal.mp4"
```

---

## ✅ Ready to Demo!

With good traffic videos, your demo will be:
- More reliable than webcam
- Consistent results every time
- Professional looking
- Easy to control

Good luck! 🚀
