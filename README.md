# AI-Based Object Detection and Tracking

## Project Overview
This project uses Artificial Intelligence and Computer Vision to detect and track objects in real-time using a webcam or a recorded video.

It uses a pretrained YOLO model for object detection and ByteTrack for object tracking.

## Technologies Used
- Python
- YOLO (Ultralytics)
- OpenCV
- ByteTrack
- NumPy

## Features
- Real-time object detection using webcam
- Object detection from video files
- Bounding boxes around detected objects
- Object tracking with unique IDs
- FPS display
- Object count display

## Installation

```bash
pip install -r requirements.txt
```

## Run the Project

### Webcam
```bash
python main.py
```

### Video File
```bash
python main.py --source "C:/path/to/your/video.mp4"
```

Press **Q** to exit the application.

## Project Structure

```text
Object-Detection-and-Tracking/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── videos/
└── venv/
```

## AI Model
YOLO pretrained model is used to detect objects, and ByteTrack is used to track detected objects across video frames.

## Author
Bharathi Selvan T
