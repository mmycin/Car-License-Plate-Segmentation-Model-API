from fastapi import FastAPI, File, UploadFile, Query
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from ultralytics import YOLO
import os
import shutil
from datetime import datetime
import uuid
import pathlib
import uvicorn

app = FastAPI(title="License Plate Segmentation API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load YOLO model once
model = YOLO("./model/best.optimized.pt")

OUTPUT_DIR = "./runs"
TEMP_DIR = "./temp"
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)


@app.post("/predict")
async def predict(image: UploadFile = File(...)):
    uid = uuid.uuid4().hex[:8]
    filename = f"{uid}_{os.path.basename(image.filename)}"
    temp_path = os.path.join(TEMP_DIR, filename)

    # Save uploaded image temporarily
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    # YOLO output folder
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    output_folder_name = f"segment/predict_{timestamp}"
    output_folder = os.path.join(OUTPUT_DIR, output_folder_name)

    results = model.predict(
        source=temp_path,
        save=True,
        conf=0.25,
        project=OUTPUT_DIR,
        name=output_folder_name,
        exist_ok=False,
        verbose=False,
    )

    response_data = []
    for result in results:
        for box in result.boxes:
            xyxy = box.xyxy.tolist()[0]
            conf = float(box.conf[0])
            cls = int(box.cls[0])
            response_data.append({"xyxy": xyxy, "confidence": conf, "class": cls})

    os.remove(temp_path)  # remove temp file immediately

    # Get YOLO saved image (if any)
    saved_files = [
        f for f in os.listdir(output_folder) if f.lower().endswith((".jpg", ".png"))
    ]
    saved_image_path = os.path.join(output_folder, saved_files[0]) if saved_files else None

    if saved_image_path:
        safe_path = pathlib.Path(saved_image_path).as_posix()
        view_url = f"/view?path={safe_path}&_={uuid.uuid4().hex}"  # cache-busting query
    else:
        safe_path = None
        view_url = None

    return JSONResponse(
        {
            "message": "Prediction successful",
            "saved_image": safe_path,
            "detections": response_data,
            "view_url": view_url,
        }
    )


@app.get("/view")
def view_result(
    path: str = Query(..., description="Full or relative path to the image file"),
):
    abs_path = os.path.abspath(path)
    base_dir = os.path.abspath(".")

    if not abs_path.startswith(base_dir):
        return JSONResponse({"error": "Access denied"}, status_code=403)

    if not os.path.exists(abs_path):
        return JSONResponse({"error": f"File not found: {abs_path}"}, status_code=404)

    return FileResponse(
        abs_path,
        headers={
            "Cache-Control": "no-store, no-cache, must-revalidate, max-age=0",
            "Pragma": "no-cache",
        },
    )


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, workers=1)
