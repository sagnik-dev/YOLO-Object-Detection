
# 🎯 Object Detection Using YOLO

**InternID:** `CITS6320`

## 📌 Project Overview

Object detection is an important Computer Vision task that enables machines to identify and locate objects within images and video streams.

This project implements an  **Object Detection System using YOLO (You Only Look Once)** . The system can identify multiple objects in an image, video, or real-time webcam stream and display their bounding boxes and confidence scores.

The project also includes a **Streamlit web application** that allows users to upload an image and perform object detection through an interactive interface.

---

## 🎯 Objectives

The main objectives of this project are:

* Detect multiple objects in images.
* Perform real-time object detection using a webcam.
* Process video files for object detection.
* Display bounding boxes around detected objects.
* Display confidence scores for predictions.
* Provide an interactive web interface.
* Demonstrate the practical application of Deep Learning in Computer Vision.

---

## 🧠 What is YOLO?

**YOLO (You Only Look Once)** is a family of real-time object detection models.

Unlike traditional computer vision approaches that may require multiple stages, YOLO performs object detection through a single model pipeline.

For each detected object, the model provides information such as:

* Object class
* Bounding box
* Confidence score

Ultralytics provides a Python interface for loading YOLO models, performing prediction, training custom models, validation, tracking, and exporting models.

---

## 🚀 Features

### 1. Image Detection

Upload an image and detect objects automatically.

### 2. Video Detection

Process a video and detect objects frame by frame.

### 3. Real-Time Webcam Detection

Use the computer's webcam to perform live object detection.

### 4. Confidence Threshold

Users can control the minimum confidence required for a detection.

### 5. Bounding Boxes

Detected objects are displayed with bounding boxes.

### 6. Interactive Web Application

A Streamlit interface provides an easy way to test the model without writing commands manually.

---

## 🛠️ Technologies Used

| Technology  | Purpose                    |
| ----------- | -------------------------- |
| Python      | Programming                |
| YOLO        | Object Detection           |
| Ultralytics | YOLO implementation        |
| OpenCV      | Image and video processing |
| NumPy       | Numerical operations       |
| Pillow      | Image handling             |
| Streamlit   | Web interface              |

---

## 📂 Project Structure

```text
YOLO-Object-Detection/
│
├── app.py
├── detect_image.py
├── detect_video.py
├── webcam.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── input/
│   ├── images/
│   └── videos/
│
└── output/
    ├── images/
    └── videos/
```

---

## ⚙️ Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/sagnik-dev/yolo-object-detection.git
```

```bash
cd yolo-object-detection
```

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🖼️ Image Detection

Place an image inside:

```text
input/images/
```

Then run:

```bash
python detect_image.py --image input/images/test.jpg
```

The detected image will be saved inside the output directory.

---

## 🎥 Video Detection

Place a video inside:

```text
input/videos/
```

Then run:

```bash
python detect_video.py --video input/videos/test.mp4
```

---

## 📷 Real-Time Webcam Detection

Run:

```bash
python webcam.py
```

The webcam will open and YOLO will detect objects in real time.

Press:

```text
q
```

to exit.

---

## 🌐 Streamlit Web Application

Start the application with:

```bash
streamlit run app.py
```

The application allows users to:

1. Upload an image.
2. Select a confidence threshold.
3. Run object detection.
4. View the original image.
5. View the detected image.
6. View detected object names.
7. View confidence scores.

---

## 🔬 Detection Workflow

```text
Input Image / Video / Webcam
             ↓
        Image Frame
             ↓
      YOLO Preprocessing
             ↓
       YOLO Detection
             ↓
   Bounding Box Prediction
             ↓
      Confidence Score
             ↓
       Object Class
             ↓
     Annotated Output
```

---

## 📊 Output

For each detected object, the system provides:

```text
Object Name
Confidence Score
Bounding Box
```

Example:

```text
person     94.21%
car        88.47%
bicycle    81.32%
```

The exact predictions depend on the input image.

---

## 🔮 Future Improvements

Future versions of the project can include:

* Custom dataset training.
* Custom object classes.
* Object tracking.
* Object counting.
* Real-time vehicle detection.
* People counting.
* Traffic monitoring.
* Deployment on cloud platforms.
* Mobile application integration.
* ONNX/TensorRT deployment.
* Edge-device deployment.

Ultralytics also provides tracking and model export functionality for deployment-oriented workflows.

---

## 📈 Custom Dataset Training

The project can later be extended to train YOLO on a custom dataset.

A YOLO dataset configuration can be supplied to the training API:

```python
from ultralytics import YOLO

model = YOLO("yolo26n.pt")

model.train(
    data="dataset.yaml",
    epochs=50,
    imgsz=640
)
```

Ultralytics recommends starting from pretrained weights when training on a custom dataset.

---

## ⚠️ Limitations

The detection performance depends on:

* Image quality.
* Lighting conditions.
* Object size.
* Camera angle.
* Model version.
* Confidence threshold.
* Training data.
* Hardware performance.

Objects that are very small, heavily occluded, or outside the model's learned classes may not be detected correctly.

---

## 🌍 Real-World Applications

YOLO-based object detection can be applied to:

* Smart surveillance
* Traffic monitoring
* Vehicle detection
* Pedestrian detection
* Retail analytics
* Industrial inspection
* Robotics
* Smart cities
* Autonomous systems
* Security systems

---

## 👨‍💻 Internship Information

**InternID:** `CITS6320`

**Project:** Object Detection Using YOLO

**Category:** Computer Vision / Deep Learning

---

## 📜 License

This project is developed for educational and internship purposes.

The project uses the Ultralytics YOLO framework. Review the applicable Ultralytics licensing terms before using the software or trained models commercially.

---

## ⭐ Acknowledgement

This project demonstrates the application of **Deep Learning and Computer Vision** for automated object detection using YOLO.
