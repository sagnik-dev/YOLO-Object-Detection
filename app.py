import streamlit as st
from ultralytics import YOLO
from PIL import Image
import tempfile
import os

# Page configuration

st.set_page_config(
page_title="YOLO Object Detection",
page_icon="🎯",
layout="wide"
)

@st.cache_resource
def load_model():
return YOLO("yolo26n.pt")

model = load_model()

# Title

st.title("🎯 Real-Time Object Detection using YOLO")

st.markdown(
"""
Upload an image and the YOLO model will automatically
detect objects, draw bounding boxes, and display
confidence scores.
"""
)

# Sidebar

st.sidebar.header("Detection Settings")

confidence = st.sidebar.slider(
"Confidence Threshold",
min_value=0.10,
max_value=0.90,
value=0.25,
step=0.05
)

# File upload

uploaded_file = st.file_uploader(
"Upload an Image",
type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

```
# Read image
image = Image.open(uploaded_file)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Original Image")
    st.image(
        image,
        use_container_width=True
    )

# Save temporary image
with tempfile.NamedTemporaryFile(
    delete=False,
    suffix=".jpg"
) as temp_file:

    image.save(temp_file.name)
    temp_path = temp_file.name

# Prediction
results = model.predict(
    source=temp_path,
    conf=confidence,
    verbose=False
)

# Annotated result
annotated_image = results[0].plot()

with col2:
    st.subheader("Detection Result")

    st.image(
        annotated_image,
        channels="BGR",
        use_container_width=True
    )

# Detection information
st.subheader("Detected Objects")

boxes = results[0].boxes

if boxes is not None and len(boxes) > 0:

    detections = []

    for box in boxes:

        class_id = int(box.cls[0])
        confidence_score = float(box.conf[0])

        class_name = model.names[class_id]

        detections.append(
            {
                "Object": class_name,
                "Confidence": f"{confidence_score * 100:.2f}%"
            }
        )

    st.table(detections)

else:
    st.warning("No objects detected.")

# Remove temporary file
os.remove(temp_path)
```

st.markdown("---")

st.caption(
"Object Detection using Ultralytics YOLO | InternID: CITS6320"
)
