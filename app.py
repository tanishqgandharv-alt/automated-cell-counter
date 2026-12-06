
import streamlit as st
import cv2
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Automated Cell Counter",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 Automated Cell Counter")
st.caption("Biomedical Image Processing | OpenCV")

st.sidebar.header("Detection Settings")

min_area = st.sidebar.slider(
    "Minimum Cell Area",
    10, 1000, 100
)

blur_value = st.sidebar.slider(
    "Noise Reduction",
    1, 15, 5, step=2
)

uploaded_file = st.file_uploader(
    "Upload a microscopy image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    file_bytes = np.asarray(
        bytearray(uploaded_file.read()),
        dtype=np.uint8
    )

    image = cv2.imdecode(
        file_bytes,
        cv2.IMREAD_COLOR
    )

    if image is None:
        st.error("Unable to read image.")
        st.stop()

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    blurred = cv2.GaussianBlur(
        gray,
        (blur_value, blur_value),
        0
    )

    _, threshold = cv2.threshold(
        blurred,
        0,
        255,
        cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )

    kernel = np.ones((3, 3), np.uint8)

    cleaned = cv2.morphologyEx(
        threshold,
        cv2.MORPH_OPEN,
        kernel
    )

    contours, _ = cv2.findContours(
        cleaned,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    output = image.copy()
    cell_count = 0

    for contour in contours:

        area = cv2.contourArea(contour)

        if area >= min_area:

            cell_count += 1

            x, y, w, h = cv2.boundingRect(contour)

            cv2.rectangle(
                output,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            cv2.putText(
                output,
                str(cell_count),
                (x, y - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 0, 255),
                1
            )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(
            cv2.cvtColor(image, cv2.COLOR_BGR2RGB),
            use_container_width=True
        )

    with col2:
        st.subheader("Detected Cells")
        st.image(
            cv2.cvtColor(output, cv2.COLOR_BGR2RGB),
            use_container_width=True
        )

    st.metric("Detected Cell Count", cell_count)

    with st.expander("View image processing stages"):

        st.image(gray, caption="Grayscale Image")

        st.image(blurred, caption="Gaussian Blur")

        st.image(threshold, caption="Otsu Thresholding")

        st.image(cleaned, caption="Morphological Opening")

else:
    st.info("Upload a microscopy image to begin cell detection.")
