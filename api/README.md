
# License Plate Segmentation API

A **fast and simple REST API** for detecting and segmenting car license plates from images using **YOLO (Ultralytics)**. This API allows you to upload an image and receive:

* Bounding boxes of detected license plates
* Confidence scores
* Annotated image ready for viewing or download

It’s ideal for integration with web apps, mobile apps, or backend services that require **automatic license plate detection**.

---

## **Table of Contents**

1. [Features](#features)
2. [Tech Stack](#tech-stack)
3. [Installation](#installation)
4. [Usage](#usage)

   * [Run API](#run-api)
   * [Predict Endpoint](#predict-endpoint)
   * [View Endpoint](#view-endpoint)
5. [Frontend Integration](#frontend-integration)
6. [Advanced Notes](#advanced-notes)
7. [License](#license)

---

## **Features**

* Detect and segment license plates in images using **YOLOv8**.
* Returns **bounding boxes, class IDs, confidence scores**.
* Provides a **cache-busted URL** to view the annotated image.
* Temporary files are automatically cleaned up.
* **CORS enabled** for integration with web apps or mobile apps.

---

## **Tech Stack**

* **Backend**: Python + FastAPI
* **ML Model**: YOLOv8 (Ultralytics)
* **File Handling**: Temporary storage + safe access
* **Server**: Uvicorn (ASGI)
* **CORS**: Allows cross-origin access for frontend applications

---

## **Installation**

1. Clone the repository:

```bash
git clone https://github.com/mmycin/Car-License-Plate-Segmentation-Model-API.git
cd Car-License-Plate-Segmentation-Model-API
```

2. Create and activate a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

3. Install dependencies:

```bash
pip install fastapi uvicorn ultralytics python-multipart
```

4. Place your trained YOLO model in the `./model/` folder:

```
./model/best.optimized.pt
```

5. Create required directories (optional, API will create automatically):

```
mkdir runs temp
```

---

## **Usage**

### **Run the API**

```bash
python main.py
```

* Server runs on `http://0.0.0.0:8000` by default.
* OpenAPI docs available at: `http://127.0.0.1:8000/docs`
* ReDoc docs: `http://127.0.0.1:8000/redoc`

---

### **Predict Endpoint**

**POST** `/predict` — upload an image and get segmentation results.

* **Request**:

```http
POST http://127.0.0.1:8000/predict
Content-Type: multipart/form-data
Form-Data:
  image: <your-image-file.jpg>
```

* **Response**:

```json
{
  "message": "Prediction successful",
  "saved_image": "./runs/segment/predict_20251112_025525/car1.jpg",
  "detections": [
    {
      "xyxy": [287, 457, 389, 551],
      "confidence": 0.93,
      "class": 0
    }
  ],
  "view_url": "/view?path=./runs/segment/predict_20251112_025525/car1.jpg&_=abc123"
}
```

* `detections` → list of license plate bounding boxes
* `view_url` → safe URL to view the annotated image

---

### **View Endpoint**

**GET** `/view` — serve annotated images.

* **Request**:

```http
GET http://127.0.0.1:8000/view?path=./runs/segment/predict_20251112_025525/car1.jpg
```

* **Notes**:

  * Prevents access to files outside project directory.
  * Returns the image with `Cache-Control: no-cache` headers for **fresh view each time**.

---

## **Frontend Integration**

You can integrate this API in **web apps, mobile apps, or desktop apps**.

### **1. Web frontend example (JavaScript)**

```javascript
async function predictLicensePlate(file) {
  const formData = new FormData();
  formData.append("image", file);

  const res = await fetch("http://127.0.0.1:8000/predict", {
    method: "POST",
    body: formData
  });
  
  const data = await res.json();
  console.log(data.detections);
  
  const img = document.createElement("img");
  img.src = `http://127.0.0.1:8000${data.view_url}`;
  document.body.appendChild(img);
}
```

### **2. Mobile App / React Native**

* Use **fetch API** or **Axios** to POST image files.
* Parse JSON response and display the annotated image using the `view_url`.

---

## **Advanced Notes**

* **Temporary files**: `TEMP_DIR` cleans up after each request.
* **Caching**: `view_url` contains `_={uuid}` to avoid stale images in browsers.
* **Scaling**: For high-throughput, consider **async queue** and GPU inference for YOLO.
* **Real-time video**: For webcam integration, WebSocket or WebRTC is recommended instead of `/predict` endpoint.

---

## **Where to Integrate**

* **Standalone Web App**: JavaScript frontend calls `/predict` for uploaded images.
* **Mobile App**: iOS / Android apps can call `/predict` via HTTP POST.
* **Backend Service**: Integrate with existing Python or Node.js backend.
* **Automation Pipelines**: Use `/predict` in batch scripts to process images automatically.

---

## **Future Improvements**

* **Real-time segmentation** using WebSockets or WebRTC.
* **Custom logging** and monitoring for production deployments.