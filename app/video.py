import streamlit as st
from ultralytics import YOLO
import cv2
import numpy as np

MODEL_Small_Path = "./model/license_plate_detector.pt"
MODEL_Large_Path = "./model/best.optimized.pt"

# Load YOLO model once
model = YOLO(MODEL_Large_Path)


def main():
    st.set_page_config(page_title="Realtime License Plate Detection", layout="wide")
    st.title("🚗 Real-time License Plate Detection (YOLO + Streamlit)")

    st.markdown(
        """
        🎥 **Instructions**
        - Click **Start Camera** to begin live detection  
        - Click **Stop Camera** to end the session
        """
    )

    # Maintain camera state between reruns
    if "run" not in st.session_state:
        st.session_state.run = False

    # Control buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("▶️ Start Camera"):
            st.session_state.run = True
    with col2:
        if st.button("⏹ Stop Camera"):
            st.session_state.run = False

    # Display area
    frame_window = st.image([], channels="BGR", use_container_width=True)

    # Start camera feed
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        st.error("❌ Could not access the webcam.")
        return

    # Run loop until Stop pressed
    while st.session_state.run:
        ret, frame = cap.read()
        if not ret:
            st.warning("⚠️ Failed to grab frame.")
            break

        # YOLO inference
        results = model(frame, verbose=False)
        annotated_frame = results[0].plot()

        # Display
        frame_window.image(annotated_frame, channels="BGR", use_container_width=True)

        # Add a small delay to reduce CPU load
        cv2.waitKey(1)

    cap.release()
    st.write("🛑 Camera stopped.")


if __name__ == "__main__":
    main()
