Driver Drowsiness Detection System

A real-time driver drowsiness detection application developed using Python, OpenCV, MediaPipe, and Flask. The system monitors eye movements and yawning patterns through a webcam and alerts the driver when signs of drowsiness are detected.

Overview

This project uses computer vision and facial landmark detection techniques to identify driver fatigue in real time. The system calculates Eye Aspect Ratio (EAR) and Mouth Aspect Ratio (MAR) using MediaPipe Face Mesh landmarks to detect eye closure and yawning. A Flask-based web interface allows users to start and stop the detection process easily through a browser.

Features

Real-Time Driver Monitoring using webcam
Eye Blink Detection using EAR
Yawning Detection using MAR
Face Landmark Detection using MediaPipe Face Mesh
Flask Web Interface for system control
Alert System using sound notification
Attention Monitoring and Blink Counting
Lightweight and Non-Intrusive System
Real-Time Video Processing using OpenCV

HOW IT WORKS

Input Phase

The webcam captures real-time video frames of the driver.

Face Detection

MediaPipe Face Mesh detects facial landmarks from the captured frames.

Feature Extraction

The system extracts:

Eye landmarks
Mouth landmarks
EAR Calculation

Eye Aspect Ratio (EAR) is calculated to determine whether the driver's eyes are open or closed.

MAR Calculation

Mouth Aspect Ratio (MAR) is calculated to detect yawning activity.

Drowsiness Detection

If the EAR remains below the threshold for a certain number of frames, the driver is considered drowsy.

Alert Generation

A sound alarm is generated to alert the driver.

Web Interface

Flask provides browser-based controls to start and stop the detection system.



Clone or download the repository.

Install required libraries:

pip install flask
pip install opencv-python
pip install mediapipe
pip install numpy

Run the application:

python web_interface.py
Usage
Launch the Application

Run the Flask application.

Open Browser

Visit:

http://127.0.0.1:5000/
Start Detection

Click the “Start” button to begin drowsiness monitoring.

Monitor Output

The system displays:

EAR value
MAR value
Blink count
Attention percentage
Driver status (AWAKE/DROWSY)
Stop Detection

Click the “Stop” button to terminate monitoring.

Technical Details
Model Architecture
Face Detection

MediaPipe Face Mesh with 468 facial landmarks.

Detection Technique
EAR (Eye Aspect Ratio)
MAR (Mouth Aspect Ratio)
Video Processing

OpenCV captures and processes webcam frames in real time.

Backend

Flask handles routing and browser communication.

Alert System

winsound module generates warning alerts.

Input Validation

Detects face presence before processing
Prevents invalid frame processing
Uses threshold-based detection logic

Error Handling

Handles webcam access failure
Handles missing face detection
Prevents application crashes during runtime

Limitations

Performance may vary under poor lighting conditions
Accuracy may reduce when the face is partially covered
Works best with clear frontal face visibility
Depends on webcam quality

Future Enhancements

Mobile application integration
Real-time cloud monitoring
Advanced deep learning models
Driver emotion analysis
Night vision support
SMS or emergency alert integration

Contributing

Contributions, suggestions, and improvements are welcome.