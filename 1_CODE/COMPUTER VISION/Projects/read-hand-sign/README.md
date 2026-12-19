# ✋ Hand Sign & Object Analyzer

**A real-time hand gesture recognizer and palm-object inspector — powered by OpenCV, MediaPipe, and CustomTkinter.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-%E2%89%A54.8-5C3EE8?logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10.21-0097A7?logo=google&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-1F6AA5)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)

Point your webcam at your hand. The app tracks up to two hands in real time, reads simple signs such as **Fist**, **Victory**, and **Open Palm**, checks what you're holding in your palm, and streams the annotated video next to a live telemetry dashboard — all in a dark-themed desktop window.

---

## Table of Contents

- [Features](#-features)
- [Gesture Reference](#-gesture-reference)
- [Quick Start](#-quick-start)
- [Using the App](#-using-the-app)
- [How It Works](#-how-it-works)
- [Project Structure](#-project-structure)
- [Tuning & Configuration](#-tuning--configuration)
- [Dependencies](#-dependencies)
- [Troubleshooting](#-troubleshooting)

---

## ✨ Features

| | |
| --- | --- |
| **🖐️ Hand tracking** | Detects up to two hands with MediaPipe Hands and overlays the 21-point landmark skeleton. |
| **🔢 Gesture recognition** | Reads finger states from handedness and landmark positions to classify each sign. |
| **🎨 Palm object analysis** | Isolates non-skin regions inside a padded palm area, finds the largest contour, and reports its color, relative size, and bounding box on the feed. |
| **📊 Live dashboard** | Shows hands detected and, per hand, the sign, object status, and detected color. |
| **⚡ Responsive UI** | Camera capture and vision processing run on a background thread, keeping the window smooth. |
| **🪞 Selfie view** | The feed is mirrored horizontally so movement feels natural. |

### Detectable colors

`Red` · `Green` · `Blue` · `Yellow` · `Magenta` · `Cyan` · `Orange` · `Black` · `White` · `Gray` · `Unknown`

When an object is detected, a green bounding box and color label are drawn on the video, and the object status is reported as one of:

| Status | Meaning |
| --- | --- |
| `Detected` | A held object was found and analyzed. |
| `No object` | No non-skin region stood out in the palm area. |
| `Small/No object` | A candidate region was found, but it was too small to count. |
| `No Hand` | No hand landmarks were available for that frame. |
| `ROI Error` | The palm region fell outside the frame. |

---

## 🖖 Gesture Reference

| Sign | Finger pattern | Displayed as |
| --- | --- | --- |
| ✊ | No fingers raised | `Fist` |
| ☝️ | Only the index finger raised | `One` |
| ✌️ | Index and middle fingers raised | `Victory` |
| 🖐️ | All five fingers raised | `Open Palm` |
| 🔢 | Any other number of raised fingers | `Counting: N` |

---

## 🚀 Quick Start

### Requirements

- **Python 3.12** (`>=3.12,<3.13`)
- [uv](https://docs.astral.sh/uv/) (recommended) **or** plain `pip`
- An available webcam at camera index `0`

### 1. Clone the repository

```bash
git clone <repo-url>
cd read-hand-sign
```

> `.venv/` is git-ignored, so a fresh clone contains **no environment yet**. The steps below create one for you.

### 2. Install dependencies (uv — recommended)

```bash
uv sync
```

This creates a project-local `.venv/` and installs the exact versions pinned in `uv.lock` — including `mediapipe 0.10.21` and `numpy < 2.0` — so every machine gets the same working set. If you don't have Python 3.12 installed, uv reads `.python-version` and downloads a managed copy automatically.

### 3. Run the app

```bash
uv run python main.py
```

`uv run` automatically uses the project's `.venv/`, so there is nothing to activate. The window opens, the camera initializes, and detection begins within a moment. Close the window to release the camera and exit.

<details>
<summary><strong>Prefer pip instead of uv?</strong></summary>

With pip you manage the environment yourself. You must **create and activate a virtual environment first** — otherwise `pip install` writes into your global Python instead of the project.

**1. Confirm you have Python 3.12** (pip ignores `.python-version`):

```bash
python --version   # must print Python 3.12.x
```

**2. Create the project environment:**

```bash
python -m venv .venv
```

**3. Activate it** — your prompt should now start with `(.venv)`:

```powershell
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

**4. Install the dependencies into `.venv`:**

```bash
python -m pip install "customtkinter>=5.2.2" "cvzone>=1.6.1" "mediapipe==0.10.21" "numpy>=1.26,<2.0" "opencv-python>=4.8" "pillow>=10.0"
```

**5. Run the app:**

```bash
python main.py
```

Next time you open a terminal, just activate the environment and run `python main.py` — no reinstall needed.

**Notes for the pip path**

- **Verify the target environment:** `python -m pip -V` should show a path inside `read-hand-sign\.venv`. If it points to your system Python, the venv is not active — activate it and reinstall.
- **No lockfile:** pip resolves the latest versions matching the constraints above at install time, rather than using `uv.lock`. In principle this can yield slightly different builds than the uv path.
- **Don't mix tools:** after using pip, running `uv sync` against the same `.venv` will remove packages that aren't in `uv.lock` to make the environment match. Pick one workflow per clone.

</details>

---

## 🎮 Using the App

1. Raise one or two hands into the camera frame, palm facing the camera.
2. Hold the pose steady — the gesture label appears near the top of your hand and in the **Real-time Analysis** panel.
3. To analyze an object, rest it in your palm. A green box highlights the detected region, labeled with its dominant color.
4. The dashboard mirrors everything live: hands detected, per-hand sign, object status, and color. Active hand cards get a green outline.

**Tips for best results**

- Keep your hand upright, palm toward the camera, and well lit.
- Use objects that contrast clearly with your skin tone.
- Avoid cluttered or skin-colored backgrounds behind your hand.

---

## ⚙️ How It Works

```text
Webcam frame
    │
    ▼
Flip horizontally  ──►  HandTracker.find_hands()        detect + draw 21 landmarks
    │
    ▼
HandTracker.get_hand_info()                             handedness + landmarks + gesture
    │
    ▼
ObjectAnalyzer.analyze_object_in_hand()                 palm ROI ─► skin mask ─► largest contour
    │                                                   color, relative size, bounding box
    ▼
Draw overlays  ──►  RGB conversion  ──►  UI thread via self.after()  ──►  dashboard
```

1. **`main.py`** opens the webcam and starts a daemon thread (`process_camera`).
2. Each frame is mirrored and passed to **`HandTracker.find_hands()`** to detect and draw hand landmarks.
3. **`HandTracker.get_hand_info()`** returns each hand's handedness (`Left`/`Right`), landmark list, and classified gesture.
4. **`ObjectAnalyzer.analyze_object_in_hand()`** crops a padded palm region, masks out skin tones in HSV, finds the largest remaining contour, and estimates the held object's color, relative size, and bounding box.
5. The annotated frame is converted to RGB and handed to the UI thread with `self.after(...)`, which updates the camera panel and telemetry panel.

---

## 📁 Project Structure

```text
read-hand-sign/
├── main.py                 # Entry point and HandSignApp (camera loop, overlays, UI updates)
├── pyproject.toml          # Project metadata and dependency ranges
├── uv.lock                 # Locked dependency versions
├── .python-version         # Python version pin (used by uv)
├── README.md               # Project documentation
├── ui/
│   └── components.py       # CustomTkinter panels (CameraPanel, DataPanel)
└── vision/
    ├── hand_tracker.py     # MediaPipe hand tracking and gesture classification
    └── object_analyzer.py  # Palm ROI color, size, and bounding box analysis
```

---

## 🔧 Tuning & Configuration

Most behavior is driven by constants you can adjust directly in the source:

| What | Where | Default |
| --- | --- | --- |
| Camera index | `main.py` → `cv2.VideoCapture(0)` | `0` |
| Window size | `main.py` → `self.geometry(...)` | `1100x700` |
| Max hands / confidence thresholds | `vision/hand_tracker.py` → `HandTracker.__init__` | `2` hands, detection `0.7`, tracking `0.5` |
| Gesture step size | `vision/hand_tracker.py` → `get_gesture` | `-2` (fingertip above PIP joint) |
| Palm ROI padding | `vision/object_analyzer.py` → `padding` | `50` px |
| Minimum object area | `vision/object_analyzer.py` → `area < 800` | `800` px² |
| Skin HSV ranges | `vision/object_analyzer.py` → `lower_skin*` / `upper_skin*` | 2 ranges |
| Color names | `vision/object_analyzer.py` → `get_color_name` | RGB thresholds |

---

## 📦 Dependencies

| Package | Version | Role |
| --- | --- | --- |
| `customtkinter` | `>= 5.2.2` | Dark-themed desktop GUI |
| `cvzone` | `>= 1.6.1` | Declared project dependency (not currently imported by the app) |
| `mediapipe` | `== 0.10.21` | Hand landmark detection |
| `numpy` | `>= 1.26, < 2.0` | Array and mask operations |
| `opencv-python` | `>= 4.8` | Camera capture, image processing, overlays |
| `pillow` | `>= 10.0` | Converting frames for Tkinter display |

All dependencies are declared in [`pyproject.toml`](pyproject.toml) and pinned in [`uv.lock`](uv.lock). If you install manually with pip, use the exact command list in the [Quick Start](#-quick-start).

---

## 🩺 Troubleshooting

| Problem | Fix |
| --- | --- |
| Camera feed stays blank | Close other apps using the webcam and confirm it is available at index `0`. |
| `mediapipe` / `numpy` install errors | Make sure you are on Python 3.12; prefer `uv sync` (locked, compatible versions) or install into an activated `.venv` with pip. |
| pip installed packages but `import` fails | You likely installed into your global Python. Check `python -m pip -V` points inside `read-hand-sign\.venv`, activate the venv, and reinstall. |
| `uv sync` removed a package I installed with pip | Expected — `uv sync` makes `.venv` match `uv.lock` exactly. Use `uv add` for real dependencies or stay on the pip workflow. |
| Gestures misread | Keep the hand upright, palm toward the camera, fingers clearly extended or folded, and the scene well lit. |
| Object keeps showing `Small/No object` | Hold the object closer to the palm and make sure its color differs from your skin tone. |
| Color is reported as `Unknown` | The object's average color is close to a boundary between categories — try more even lighting. |

---

## 📝 Notes & Limitations

- Hand signs are recognized from finger-count and thumb-direction heuristics, not a trained gesture classifier.
- Object analysis is heuristic: it assumes the held object differs in color from skin and is the largest non-skin region in the palm area.
- Color naming uses fixed RGB thresholds and works best under even, neutral lighting.
- The app tracks at most two hands and opens camera index `0` by default.
