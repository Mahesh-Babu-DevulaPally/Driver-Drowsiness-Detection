# Import Libraries
import cv2
import mediapipe as mp
import numpy as np
import winsound   # for beep sound
# Global variable to control detection
detection_running = False
# Add Distance Function
def euclidean_distance(p1, p2):
    return np.linalg.norm(np.array(p1) - np.array(p2))
# Add EAR Function
def calculate_EAR(eye_points):
    p1, p2, p3, p4, p5, p6 = eye_points
    vertical1 = euclidean_distance(p2, p6)
    vertical2 = euclidean_distance(p3, p5)
    horizontal = euclidean_distance(p1, p4)
    ear = (vertical1 + vertical2) / (2.0 * horizontal)
    return ear
def calculate_MAR(mouth_points):
    p1, p2, p3, p4, p5, p6 = mouth_points
    vertical = euclidean_distance(p1, p2)
    horizontal = euclidean_distance(p3, p4)
    mar = vertical / horizontal
    return mar
# Setup MediaPipe Face Mesh
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()
# Eye Landmark Indexes
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]
# Mouth Landmarks
MOUTH = [13, 14, 78, 308, 82, 312]
# Thresholds
EAR_THRESHOLD = 0.22
MAR_THRESHOLD = 0.6
CLOSED_FRAMES = 20

def run_eye_detection():
    global detection_running
    detection_running = True
    # Initialize Webcam
    cap = cv2.VideoCapture(0)
    # Blink counter
    blink_count = 0
    blink_detected = False
    # Attention Score
    attention_score = 100
    counter = 0
    # Start Video Loop
    while detection_running:
        ret, frame = cap.read()
        if not ret:
            break
        # Convert BGR → RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        # Process Frame with MediaPipe
        results = face_mesh.process(rgb_frame)
        # Check if Face Found
        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                h, w, _ = frame.shape
                left_eye_points = []
                right_eye_points = []

                # LEFT EYE POINTS
                for idx in LEFT_EYE:
                    x = int(face_landmarks.landmark[idx].x * w)
                    y = int(face_landmarks.landmark[idx].y * h)
                    left_eye_points.append((x, y))
                    cv2.circle(frame, (x, y), 2, (0, 255, 0), -1)

                # RIGHT EYE POINTS
                for idx in RIGHT_EYE:
                    x = int(face_landmarks.landmark[idx].x * w)
                    y = int(face_landmarks.landmark[idx].y * h)
                    right_eye_points.append((x, y))
                    cv2.circle(frame, (x, y), 2, (0, 255, 0), -1)

                # EAR calculation
                left_EAR = calculate_EAR(left_eye_points)
                right_EAR = calculate_EAR(right_eye_points)
                EAR = (left_EAR + right_EAR) / 2
                # Blink detection
                if EAR < EAR_THRESHOLD:
                    blink_detected = True
                elif EAR > EAR_THRESHOLD and blink_detected:
                    blink_count += 1
                    blink_detected = False
                # Display blink counter
                cv2.putText(frame, f"Blinks: {blink_count}",
                            (30, 150),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1, (255, 255, 0), 2)
                # Drowsiness logic
                if EAR < EAR_THRESHOLD:
                    counter += 1
                else:
                    counter = 0
                if counter > CLOSED_FRAMES:
                    status = "DROWSY"
                    color = (0, 0, 255)
                    winsound.Beep(1000, 300)
                else:
                    status = "AWAKE"
                    color = (0, 255, 0)
                mouth_points = []
                for idx in MOUTH:
                    x = int(face_landmarks.landmark[idx].x * w)
                    y = int(face_landmarks.landmark[idx].y * h)
                    mouth_points.append((x, y))
                    cv2.circle(frame, (x, y), 2, (255, 0, 0), -1)
                MAR = calculate_MAR(mouth_points)
                if MAR > MAR_THRESHOLD:
                    cv2.putText(frame, "YAWNING ALERT!",(30, 110),cv2.FONT_HERSHEY_SIMPLEX,1, (0, 0, 255), 2)
                    winsound.Beep(1500, 300)
                cv2.putText(frame, f"MAR: {MAR:.2f}",(30, 230),cv2.FONT_HERSHEY_SIMPLEX,1, (255, 0, 255), 2)
                # Attention Score Logic
                if counter > CLOSED_FRAMES:
                    attention_score -= 0.2

                attention_score = max(0, min(100, attention_score))
                # Display attention score
                cv2.putText(frame, f"Attention: {int(attention_score)}%",
                            (30, 190),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1, (0,165,255), 2)

                # Display Status
                cv2.putText(frame, f"Status: {status}",(30, 70),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1, color, 2)
                # Display EAR
                cv2.putText(frame, f"EAR: {EAR:.2f}",
                            (30, 30),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1, (0, 255, 0), 2)
        # Show Output Window
        cv2.imshow("Face Mesh", frame)
        # Manual Exit using keyboard
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
# Stop Detection Function
def stop_detection():
    global detection_running
    detection_running = False