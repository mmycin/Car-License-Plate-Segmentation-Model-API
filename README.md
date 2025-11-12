# License Plate Detection Suite (YOLO + FastAPI + Streamlit)

> Real-time **license plate detection** system powered by **YOLOv8**, featuring a **FastAPI backend** for image prediction and a **Streamlit frontend** for interactive real-time detection.

---

## 🧠 Overview

This project provides a complete end-to-end solution for **license plate detection** using **Ultralytics YOLOv8**.
It includes:

* 🧩 **API Service** – Detects license plates from uploaded images via a FastAPI endpoint
* 💻 **App Interface** – Streamlit-based UI for live webcam or single image detection
* 📦 Modular structure for easy deployment, experimentation, and integration

---

## 📂 Project Structure

```
LicensePlateDetection/
├── api/                        # FastAPI Backend
│   ├── main.py                 # License Plate Detection API
│   ├── model/                  # YOLOv8 model weights
│   ├── test/                   # Test scripts and demo client
│   ├── test_images/            # Sample input images
│   ├── pyproject.toml
│   ├── uv.lock
│   └── README.md
│
├── app/                        # Streamlit Frontend
│   ├── image.py                # Single image detection (webcam capture)
│   ├── video.py                # Live video feed detection
│   ├── model/                  # YOLOv8 model weights for app
│   ├── pyproject.toml
│   ├── uv.lock
│   └── README.md
│
├── pyproject.toml              # Root dependency/project config
├── uv.lock
└── README.md                   # ← You are here (central documentation)
```

---

## 🧩 Components

### 🧱 1. FastAPI Backend (`api/`)

A lightweight and production-ready REST API for YOLO-based license plate detection.

#### 📌 Endpoints

| Method | Endpoint         | Description                                                                   |
| ------ | ---------------- | ----------------------------------------------------------------------------- |
| `POST` | `/predict`       | Accepts an uploaded image and returns detected bounding boxes with confidence |
| `GET`  | `/view?path=...` | Serves the annotated YOLO output image                                        |

#### 🧪 Example Usage (cURL)

```bash
curl -X POST "http://localhost:8000/predict" \
  -F "image=@./api/test_images/car1.jpg"
```

**Response:**

```json
{
  "message": "Prediction successful",
  "saved_image": "./runs/segment/predict_20251112_153045_245674/image0.jpg",
  "detections": [
    {
      "xyxy": [120.0, 230.0, 340.0, 290.0],
      "confidence": 0.91,
      "class": 0
    }
  ],
  "view_url": "/view?path=./runs/segment/predict_20251112_153045_245674/image0.jpg"
}
```

**Run Backend:**

```bash
cd api
uv run python main.py
# or
python main.py
```

---

### 💻 2. Streamlit Frontend (`app/`)

Interactive web app for real-time YOLO-based license plate detection.

#### 🧰 Modes

| Script     | Mode          | Description                                    |
| ---------- | ------------- | ---------------------------------------------- |
| `image.py` | 📷 Image Mode | Capture a single frame using webcam and detect |
| `video.py` | 🎥 Video Mode | Continuous real-time detection via webcam      |

**Run Frontend:**

```bash
cd app
streamlit run image.py
# or for video
streamlit run video.py
```

---

## ⚙️ Setup Instructions

### Clone the repository

```bash
git clone https://github.com/mmycin/Car-License-Plate-Segmentation.git
cd Car-License-Plate-Segmentation
```

### Install dependencies (using [uv](https://docs.astral.sh/uv/) or pip)

#### Option A – Using uv (recommended)

```bash
uv sync
```

#### Option B – Using pip

```bash
pip install -r requirements.txt
# or install manually:
pip install fastapi uvicorn streamlit ultralytics opencv-python pillow numpy
```

### Add YOLOv8 model weights

Place your trained or pre-downloaded `.pt` model files in:

```
api/model/
app/model/
```

Example:

```
model/
├── best.optimized.pt
├── license_plate_detector 5.2MB.pt
└── license_plate_detector 6MB.pt
```

---

## 🔍 Sample Workflow

### 🧱 Backend Prediction:

1. Run `uv run python main.py`
2. Open `http://localhost:8000/docs`
3. Upload a sample image under `/predict` endpoint
4. Get results + bounding box coordinates + annotated output

### 💻 Frontend Detection:

1. Run `streamlit run app/image.py`
2. Enable webcam
3. Capture an image or start video feed
4. See detection results instantly in the browser

---

## 🧾 Example Output

**Detected Image:**

```
license_plate (Confidence: 0.93)
[x1=112, y1=204, x2=345, y2=270]
```

**JSON Response:**

```json
{
  "detections": [
    {"xyxy": [112, 204, 345, 270], "confidence": 0.93, "class": 0}
  ]
}
```

---

## 🧠 Tech Stack

| Layer    | Technology            |
| -------- | --------------------- |
| Backend  | FastAPI, Uvicorn      |
| Frontend | Streamlit             |
| Model    | YOLOv8 (Ultralytics)  |
| Language | Python 3.10+          |
| CV Tools | OpenCV, Pillow, NumPy |

---

## 🧪 Testing & Demos

Inside `/api/test`:

* `server.py` — Local test server to forward images to API
* `client.html` — Simple HTML test client
* `another.py` — Alternate test script

Inside `/api/test_images`:

* Ready-to-use car images for testing the detection pipeline.

---

## 🧱 Deployment Notes

* Both API and App can run independently.
* For production, host `api/` on a cloud VM or container (e.g., Render, Fly.io, Railway).
* Serve `app/` for frontend interaction or connect it to your API endpoint.
* YOLO model size and GPU availability affect performance — optimize models for your hardware.

---

## 🪪 License

This project is released under the **MIT License**.
Feel free to use, modify, and distribute with attribution.

---

## ⭐ Acknowledgements

* [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
* [FastAPI](https://fastapi.tiangolo.com/)
* [Streamlit](https://streamlit.io/)
* [OpenCV](https://opencv.org/)
