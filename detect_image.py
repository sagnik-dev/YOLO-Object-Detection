from ultralytics import YOLO
from pathlib import Path
import argparse

def detect_image(image_path, output_dir="output/images"):
# Load pretrained YOLO model
model = YOLO("yolo26n.pt")

```
# Create output directory
Path(output_dir).mkdir(parents=True, exist_ok=True)

# Run object detection
results = model.predict(
    source=image_path,
    conf=0.25,
    save=True,
    project=output_dir,
    name="prediction",
    exist_ok=True
)

print("Detection completed.")
print(f"Results saved to: {output_dir}/prediction")

# Display detected objects
for result in results:
    if result.boxes is None:
        continue

    print("\nDetected Objects:")

    for box in result.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        class_name = model.names[class_id]

        print(
            f"- {class_name}: "
            f"{confidence * 100:.2f}% confidence"
        )
```

if **name** == "**main**":
parser = argparse.ArgumentParser(
description="YOLO Object Detection on Images"
)

```
parser.add_argument(
    "--image",
    required=True,
    help="Path to input image"
)

args = parser.parse_args()

detect_image(args.image)
```
