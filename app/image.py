import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np

MODEL_Small_Path = "./model/license_plate_detector.pt"
MODEL_Large_Path = "./model/best.optimized.pt"

# Load YOLO model
model = YOLO(MODEL_Large_Path)


def main() -> None:
    st.set_page_config(
        page_title="License Plate Detection (Realtime)", layout="centered"
    )
    st.title("🚗 Real-time License Plate Detection")
    st.markdown("Use your webcam for **live YOLO-based license plate detection**.")

    use_camera = st.checkbox("📷 Enable Camera Stream", value=False)

    if not use_camera:
        st.info("Enable the camera to start detection.")
        return

    # Place camera input outside loop to avoid duplicate element error
    img_file = st.camera_input("Take a picture", key="camera")

    if img_file is not None:
        image = Image.open(img_file).convert("RGB")
        frame = np.array(image)

        with st.spinner("Detecting license plates..."):
            results = model(frame)

        annotated_frame = results[0].plot()
        st.image(annotated_frame, channels="BGR", use_container_width=True)

        st.subheader("Detection Details")
        for box in results[0].boxes:
            cls = model.names[int(box.cls[0])]
            conf = float(box.conf[0])
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            st.write(
                f"**{cls}** (Confidence: {conf:.2f}) — "
                f"[x1={x1:.0f}, y1={y1:.0f}, x2={x2:.0f}, y2={y2:.0f}]"
            )

        st.success("Detection complete ✅")
    else:
        st.warning("Please capture an image from the camera.")


if __name__ == "__main__":
    main()
