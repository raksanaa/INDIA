# 🚀 QUICK START - SmartFlow AI

## ⚡ Run in 3 Steps

### Step 1: First Time Setup (Only Once)
Double-click: **SETUP.bat**

This installs all dependencies (takes 5-10 minutes)

---

### Step 2: Start the Demo
Double-click: **START_DEMO.bat**

This starts both backend and frontend servers.

---

### Step 3: Open Browser
Go to: **http://localhost:5173**

You should see the SmartFlow AI dashboard!

---

## 🔧 If Frontend Won't Start

Run: **smartflow-dashboard/FIX_FRONTEND.bat**

Then try START_DEMO.bat again.

---

## 📹 What You'll See

1. **Live Video Feed** - YOLO detecting vehicles in real-time
2. **Vehicle Counts** - Number of cars, buses, bikes per lane
3. **Smart Signals** - Green light timing adjusting automatically
4. **Emergency Mode** - Ambulance detection and green corridor

---

## 🎯 For Hackathon Demo

1. Run START_DEMO.bat before judges arrive
2. Open http://localhost:5173 in fullscreen
3. Point to vehicle detection boxes
4. Show how signal timing changes based on density
5. Explain emergency vehicle priority

---

## 📚 More Info

- **Full Guide:** README.md
- **Presentation Tips:** PRESENTATION_GUIDE.md
- **Demo Videos:** See PRESENTATION_GUIDE.md

---

## ❓ Troubleshooting

**Backend won't start:**
```bash
pip install -r requirements.txt
python app.py
```

**Frontend won't start:**
```bash
cd smartflow-dashboard
npm install
npm run dev
```

**No video showing:**
- Check if backend is running on port 5000
- Verify webcam is connected
- Or use a traffic video file (edit app.py line 23)

---

## 🏆 You're Ready!

Your prototype is production-ready. Good luck with the hackathon! 🚀
