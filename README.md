# Vision AI Object Detection Pipeline

An end-to-end computer vision project that detects and classifies objects in an image using the YOLOv8 Nano model. The system identifies multiple object categories, draws bounding boxes with confidence scores, and generates a detection summary.

---

## Features

- Detect multiple objects using YOLOv8 Nano
- Draw bounding boxes and class labels
- Display confidence scores
- Compare detections using different confidence thresholds
- Generate a detection summary
- Save annotated output images

---

## Technologies Used

- Python
- OpenCV
- Ultralytics YOLOv8
- NumPy

---

## Project Structure

```
VisionAI-Object-Detection/
│
├── images/
│   └── input.png
│
├── output/
│   ├── detected_output_conf025.jpg
│   └── detected_output_conf050.jpg
│
├── main.py
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## Workflow

```
Input Image
      │
      ▼
Load YOLOv8 Model
      │
      ▼
Run Object Detection
      │
      ▼
Generate Bounding Boxes
      │
      ▼
Display Labels & Confidence Scores
      │
      ▼
Detection Summary
      │
      ▼
Save Output Image
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/rexter001/VisionAI-Object-Detection.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run

```bash
python main.py
```

---

## Sample Output

### Detection Summary

```
===== Detection Summary =====

Car         : 20
Motorcycle  : 1
Person      : 5
Truck       : 2

------------------------------
Total Objects: 28
```

The project also saves two annotated output images:

- `detected_output_conf025.jpg` (Lower confidence threshold)
- `detected_output_conf050.jpg` (Higher confidence threshold)

This comparison demonstrates how confidence thresholds affect object detection results by balancing detection sensitivity and false positives.

---

## Future Improvements

- Video object detection
- Real-time webcam detection
- Custom dataset training
- Instance segmentation
- Object tracking using DeepSORT or ByteTrack

---

## Author

- [@Khaja Mastan Shaik](https://github.com/rexter001)

---

## License

This project is licensed under the MIT License.