import cv2
import time
import os
from ultralytics import YOLO


# Load YOLO model
model = YOLO("yolo11n.pt")


print("\n==============================")
print(" Object Detection & Tracking")
print("==============================")
print("1. Use Webcam")
print("2. Use Video File")

choice = input("\nEnter your choice (1 or 2): ").strip()


# Select video source
if choice == "1":
    cap = cv2.VideoCapture(0)
    source_name = "webcam"

elif choice == "2":
    video_path = input("Enter video file path: ").strip()
    video_path = video_path.strip('"')

    if not os.path.exists(video_path):
        print("Error: Video file not found.")
        exit()

    cap = cv2.VideoCapture(video_path)
    source_name = "video"

else:
    print("Invalid choice.")
    exit()


# Check video source
if not cap.isOpened():
    print("Error: Could not open video source.")
    exit()


# Get video dimensions
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

video_fps = cap.get(cv2.CAP_PROP_FPS)

if video_fps <= 0:
    video_fps = 30


# Output video
output_file = "output_tracking.mp4"

fourcc = cv2.VideoWriter_fourcc(*"mp4v")

writer = cv2.VideoWriter(
    output_file,
    fourcc,
    video_fps,
    (width, height)
)


print("\nVideo started.")
print("Q = Quit")
print("S = Save Screenshot")
print("Output:", output_file)


# FPS calculation
previous_time = time.time()


while True:

    success, frame = cap.read()

    if not success:
        break


    # YOLO object detection + tracking
    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        verbose=False
    )


    # Draw detections
    annotated_frame = results[0].plot()


    # Number of detected objects
    object_count = len(results[0].boxes)


    # Calculate FPS
    current_time = time.time()
    elapsed_time = current_time - previous_time

    if elapsed_time > 0:
        fps = 1 / elapsed_time
    else:
        fps = 0

    previous_time = current_time


    # Display information
    cv2.putText(
        annotated_frame,
        f"Objects: {object_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        annotated_frame,
        f"FPS: {fps:.1f}",
        (20, 75),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        annotated_frame,
        f"Source: {source_name}",
        (20, 110),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )


    # Save processed frame
    writer.write(annotated_frame)


    # Show output
    cv2.imshow(
        "YOLO Object Detection and Tracking",
        annotated_frame
    )


    # Keyboard controls
    key = cv2.waitKey(1) & 0xFF


    # Q = Quit
    if key == ord("q"):
        break


    # S = Screenshot
    elif key == ord("s"):

        screenshot_name = "detection_screenshot.jpg"

        cv2.imwrite(
            screenshot_name,
            annotated_frame
        )

        print(
            f"Screenshot saved as {screenshot_name}"
        )


# Release resources
cap.release()
writer.release()
cv2.destroyAllWindows()


print("\n==============================")
print(" Processing completed")
print("==============================")
print(f"Output video: {output_file}")