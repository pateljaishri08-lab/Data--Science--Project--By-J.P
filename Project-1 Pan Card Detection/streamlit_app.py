
import streamlit as st
import cv2
import numpy as np
from PIL import Image
from skimage.metrics import structural_similarity
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="PAN Card Tampering Detection",
    page_icon="🪪",
    layout="wide"
)

st.title("🪪 PAN Card Tampering Detection")
st.write("Upload a PAN card image to compare it with the original reference image.")

# Original image path
BASE_DIR = Path(__file__).resolve().parent
ORIGINAL_PATH = BASE_DIR / "sample_data" / "original.jpg"

# Check original image
if not ORIGINAL_PATH.exists():
    st.error("Original reference image not found!")
    st.stop()

# Upload image
uploaded_file = st.file_uploader(
    "Upload PAN Card Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    # Read original image
    original = Image.open(ORIGINAL_PATH).convert("RGB")
    original = original.resize((250, 160))

    # Read uploaded image
    uploaded = Image.open(uploaded_file).convert("RGB")
    uploaded = uploaded.resize((250, 160))

    # Convert images to numpy arrays
    original_array = np.array(original)
    uploaded_array = np.array(uploaded)

    # Convert to grayscale
    original_gray = cv2.cvtColor(
        original_array, cv2.COLOR_RGB2GRAY
    )
    uploaded_gray = cv2.cvtColor(
        uploaded_array, cv2.COLOR_RGB2GRAY
    )

    # Calculate SSIM
    score, diff = structural_similarity(
        original_gray,
        uploaded_gray,
        full=True,
        data_range=255
    )

    # Difference image
    diff = (diff * 255).astype("uint8")

    # Threshold
    thresh = cv2.threshold(
        diff,
        0,
        255,
        cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU
    )[1]

    # Find contours
    contours, _ = cv2.findContours(
        thresh.copy(),
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # Draw rectangles
    original_output = original_array.copy()
    uploaded_output = uploaded_array.copy()

    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)

        cv2.rectangle(
            original_output,
            (x, y),
            (x + w, y + h),
            (255, 0, 0),
            2
        )

        cv2.rectangle(
            uploaded_output,
            (x, y),
            (x + w, y + h),
            (255, 0, 0),
            2
        )

    # Display results
    st.subheader("Detection Results")

    st.metric(
        "Image Similarity",
        f"{score * 100:.2f}%"
    )

    st.caption(
        "This percentage represents visual similarity "
        "with the reference image, not official PAN authenticity."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(original_output, use_container_width=True)

    with col2:
        st.subheader("Uploaded Image")
        st.image(uploaded_output, use_container_width=True)

    st.subheader("Difference Analysis")

    col3, col4 = st.columns(2)

    with col3:
        st.write("Difference Image")
        st.image(diff, clamp=True, use_container_width=True)

    with col4:
        st.write("Threshold Image")
        st.image(thresh, clamp=True, use_container_width=True)

    st.info(
        "Red rectangles indicate detected visual differences. "
        "A low similarity score does not by itself prove tampering."
    )

else:
    st.info("Please upload a PAN card image to start detection.")
