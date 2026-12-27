
import cv2
import time
import argparse
from ultralytics import YOLO

# Input source: webcam or video file
parser = argparse.ArgumentParser()
parser.add_argument("--source", default="0")
args = parser.parse_args()

source = int(args.source) if args.source.isdigit() else args.source

# Load YOLO model
model = YOLO("yolo26n.pt")

# Open video input
cap = cv2.VideoCapture(source)

if not cap.isOpened():
    print("Error: Cannot open webcam or video!")
    exit()

prev_time = 0

print("AI Object Detection and Tracking Started!")
print("Press Q to exit.")

while True:
    success, frame = cap.read()

    if not success:
        break

    # Detect and track objects
    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        conf=0.35,
        verbose=False
    )

    # Draw bounding boxes and tracking IDs
    output = results[0].plot()

    # Count detected objects
    object_count = len(results[0].boxes)

    # Calculate FPS
    curr_time = time.time()
    fps = 1 / (curr_time - prev_time) if prev_time else 0
    prev_time = curr_time

    # Display FPS
    cv2.putText(
        output,
        f"FPS: {fps:.1f}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # Display object count
    cv2.putText(
        output,
        f"Objects: {object_count}",
        (20, 75),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # Show output
    cv2.imshow("AI Object Detection and Tracking", output)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

print("Tracking stopped successfully!")
