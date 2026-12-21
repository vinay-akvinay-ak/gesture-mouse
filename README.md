# AI Gesture Mouse

Control your computer using hand gestures with AI-powered hand tracking using MediaPipe and OpenCV.

---

# Use the app (no Python needed)

1. Open `dist\GestureMouse\` and double-click **GestureMouse.exe**.
2. Click **START**. A camera window opens and the assistant greets you.
3. Click **STOP** (or press **Q** in the camera window) to end.

If the status says **"Camera not found or in use"**, close other apps that use the webcam (Teams, Zoom, Camera) and press START again.
The first time, Windows may ask for camera and microphone access: allow both (Settings > Privacy & security > Camera / Microphone > "Let desktop apps access").

## Share it

Right-click the whole `dist\GestureMouse` folder > **Send to > Compressed (zipped) folder**, and share the zip.
The other person unzips it anywhere and runs `GestureMouse.exe`. Keep the `_internal` folder next to the exe; the exe alone will not run.
Windows SmartScreen may warn because the app is not signed: click **More info > Run anyway**.

---

# Controls

| Gesture | Action |
|---|---|
| Index finger move | Move cursor |
| Thumb + index pinch | Left click |
| Thumb + middle pinch | Right click |
| Fast swipe right / left | Next / previous page (Alt+Right / Alt+Left) |
| Thumbs up (hold ~1 s) | Open Chrome |
| Peace sign (hold ~1 s) | Pause / resume gestures |
| Q key | Exit camera window |

Voice commands (needs internet for speech recognition): stop / start assistant, pause, resume, open / close chrome, open google, open youtube, open wikipedia, google <search>, weather, play <song>, time, battery, joke, who is <name>, open notepad, open calculator, open vs code, shutdown system, restart system.

---

# Build from source

Needs Python 3.11 on Windows. From this folder:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python src\app.py
.venv\Scripts\python -m PyInstaller --noconfirm --clean GestureMouse.spec
```

The app is written to `dist\GestureMouse\`. Build with `GestureMouse.spec` only; `app.spec` and `gesture.spec` are old and do not work.
Keep `mediapipe==0.10.21`: newer versions removed the `mp.solutions.hands` API this app uses.

---

# Author

Vinayak Goud

GitHub:
https://github.com/vinay-akvinay-ak
