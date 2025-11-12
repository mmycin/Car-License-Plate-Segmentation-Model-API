
# 🚗 License Plate Detection (YOLO + Streamlit)

Real-time **license plate detection** app built with **YOLOv8** and **Streamlit**, designed for both **single image capture** and **live video feed** modes.
Easily detect and visualize license plates directly from your **webcam** — all in your browser interface!

---

## 🧠 Overview

This project demonstrates how to integrate **Ultralytics YOLOv8** models with **Streamlit** for interactive and real-time computer vision applications.

You can:

* Capture a **still image** and detect license plates (`image.py`)
* Run **live detection** using your **webcam feed** (`video.py`)
* Get detailed bounding box coordinates and confidence levels

---

## 🧩 Features

✅ **Two modes of operation**

* `image.py` → Detect plates from a single captured frame
* `video.py` → Perform real-time detection on continuous video frames

✅ **YOLOv8 model integration**

* Uses pretrained or custom-trained YOLOv8 `.pt` weights

✅ **Web-based interface**

* Built entirely with **Streamlit**
* Runs in your browser — no GUI dependencies needed

✅ **Instant visualization**

* Annotated frames shown directly after inference

✅ **Cross-platform compatibility**

* Works on Windows, macOS, and Linux
* Webcam access supported across browsers

---

## 🛠️ Installation & Setup

### Clone the repository

```bash
git clone https://github.com/mmycin/Car-License-Plate-Segmentation.git
cd Car-License-Plate-Segmentation
```

### Install dependencies

Make sure you have Python 3.8+ installed, then:

```bash
pip install -r requirements.txt
```

Or manually install:

```bash
pip install streamlit ultralytics opencv-python pillow numpy
```

### Add your YOLO models

Place your YOLOv8 model weights inside the `./model/` directory:

```
model/
├── license_plate_detector.pt
└── best.optimized.pt
```

You can use your own trained weights or pre-downloaded YOLOv8 models.

---

## 🚀 Running the Apps

### ▶️ 1. Image-based Detection

Launch the **image mode**:

```bash
streamlit run image.py
```

**Usage:**

* Enable the checkbox **“📷 Enable Camera Stream”**
* Capture an image using your webcam
* Wait for YOLO to process and view detections

---

### 🎥 2. Real-time Video Detection

Launch the **video mode**:

```bash
streamlit run video.py
```

**Usage:**

* Click **Start Camera** to begin live YOLO detection
* Click **Stop Camera** to end the session
* The detected plates will be outlined on the video feed

---

## ⚙️ File Structure

```
📂 LicensePlateDetection
 ┣ 📜 image.py          # Capture image → detect → display annotated result
 ┣ 📜 video.py          # Live YOLO detection via webcam feed
 ┣ 📂 model/            # Folder for YOLOv8 .pt weights
 ┣ 📜 requirements.txt  # Python dependencies
 ┗ 📜 README.md         # You are here
```

---

## 🧾 Example Output

### Image Mode:

```
🚗 Real-time License Plate Detection
📷 Enable Camera Stream [✔]
[DETECTION RESULT]
→ license_plate (Confidence: 0.91)
[x1=120, y1=230, x2=340, y2=290]
```

### Video Mode:

A real-time video feed appears with bounding boxes around detected plates.

---

## ⚡ Troubleshooting

| Issue                     | Possible Fix                                                                     |
| ------------------------- | -------------------------------------------------------------------------------- |
| ❌ Webcam not accessible   | Close other apps using the camera, or grant browser permission                   |
| 💤 Model loads slowly     | Use a quantized or smaller YOLOv8 model                                          |
| ⚠️ “Failed to grab frame” | Restart Streamlit or reconnect your camera                                       |
| 🧊 App freezes on mobile  | Streamlit webcam API is desktop-optimized — use `image.py` instead of `video.py` |

---

## 🧪 Tech Stack

| Component        | Technology                  |
| ---------------- | --------------------------- |
| Model            | **Ultralytics YOLOv8**      |
| UI Framework     | **Streamlit**               |
| Image Processing | **OpenCV + Pillow + NumPy** |
| Language         | **Python 3.10+**            |

---


## 📝 License

This project is open-source under the **MIT License**.
You are free to use, modify, and distribute it with attribution.

---

### ❤️ Enjoyed this project?

Star ⭐ the repo and share your own improvements!
