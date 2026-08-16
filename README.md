\# Object Detection and Tracking



A real-time object detection and tracking project built using Python, OpenCV, and YOLO. The application can work with a webcam or a recorded video and identifies objects while assigning tracking IDs to them.



\## Features



\* Real-time object detection

\* Webcam support

\* Video file support

\* Bounding boxes around detected objects

\* Object labels

\* Unique tracking IDs

\* Object counting

\* Real-time FPS display

\* Video recording

\* Screenshot capture

\* ByteTrack object tracking



\## Technologies Used



\* Python

\* OpenCV

\* YOLO11

\* Ultralytics

\* PyTorch

\* ByteTrack



\## Project Structure



```text

CodeAlpha\_Object\_Detection\_Tracking/

│

├── app.py

├── yolo11n.pt

├── requirements.txt

├── README.md

├── output\_tracking.mp4

└── detection\_screenshot.jpg

```



\## Installation



\### 1. Clone the repository



```bash

git clone <your-github-repository-url>

cd CodeAlpha\_Object\_Detection\_Tracking

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



\### 3. Activate the virtual environment



Windows PowerShell:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\## Running the Project



Run:



```bash

python app.py

```



The application will ask you to choose a video source:



```text

1\. Use Webcam

2\. Use Video File

```



\### Webcam



Enter:



```text

1

```



The application will open your webcam and start detecting and tracking objects.



\### Video File



Enter:



```text

2

```



Then provide the path of the video file.



Example:



```text

C:\\Users\\YourName\\Videos\\test.mp4

```



\## Controls



| Key | Action               |

| --- | -------------------- |

| Q   | Stop the application |

| S   | Save a screenshot    |



\## Output



The application displays:



\* Object name

\* Detection bounding box

\* Tracking ID

\* Number of detected objects

\* Processing FPS

\* Video source



The processed video is automatically saved as:



```text

output\_tracking.mp4

```



Screenshots can be saved using the `S` key:



```text

detection\_screenshot.jpg

```



\## How It Works



The webcam or video file is first read frame by frame using OpenCV.



Each frame is passed to the pretrained YOLO11 model for object detection. YOLO identifies objects such as people, cars, bottles, phones, chairs, and other supported classes.



ByteTrack is then used to track detected objects between frames. Each tracked object receives an ID, allowing the system to distinguish objects as they move through the video.



The processed frames are displayed using OpenCV and are also saved to an output video file.



\## Object Detection Pipeline



```text

Webcam / Video

&#x20;      ↓

OpenCV

&#x20;      ↓

Video Frames

&#x20;      ↓

YOLO11 Object Detection

&#x20;      ↓

ByteTrack Tracking

&#x20;      ↓

Bounding Boxes + Labels + IDs

&#x20;      ↓

OpenCV Display

&#x20;      ↓

Output Video

```



\## Example



When an object is detected, the application displays information similar to:



```text

person

ID: 1

```



and:



```text

Objects: 2

FPS: 18.5

Source: webcam

```



\## Task



This project was developed as part of an Object Detection and Tracking task involving:



\* Real-time video input

\* Pre-trained object detection

\* Bounding box visualization

\* Object tracking

\* Tracking IDs

\* Real-time output display



\## Author



\*\*Ananya Shetty\*\*



Information Technology

s

